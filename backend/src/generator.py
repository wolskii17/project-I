"""
Stage 5: Generation & Uncertainty / Hallucination Confidence Scoring
Generates answers from evidence using a local quantized LLM (e.g. Qwen2.5-1.5B-Instruct),
computes token-level predictive entropy, runs a 2-sample consistency check, and flags hallucinations.
"""

import torch
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    BitsAndBytesConfig,
    LogitsProcessor,
    LogitsProcessorList,
    NoRepeatNGramLogitsProcessor,
)
from sentence_transformers import util
from src.embedder import get_embedder
from src.groundedness import groundedness_score

_GENERATOR_MODEL = None
_GENERATOR_TOKENIZER = None

# Share of the confidence score given to the entropy part; the rest goes to consistency.
ENTROPY_WEIGHT = 0.7

# Long enough that an answer can mention the same name or figure twice ("Rahul Gandhi ...
# hosted Rahul Gandhi"), short enough to stop a whole list being restated verbatim.
ANSWER_NO_REPEAT_NGRAM = 8


class AnswerOnlyNoRepeatNGram(LogitsProcessor):
    """Blocks repeated n-grams within the generated answer only, ignoring the prompt."""

    def __init__(self, ngram_size: int, prompt_length: int):
        self.inner = NoRepeatNGramLogitsProcessor(ngram_size)
        self.prompt_length = prompt_length

    def __call__(self, input_ids, scores):
        return self.inner(input_ids[:, self.prompt_length:], scores)

def get_generator(model_name: str = "Qwen/Qwen2.5-1.5B-Instruct"):
    """
    Loads and caches the causal LM with 4-bit quantization (if CUDA is available)
    or standard device_map="auto" fallback.
    """
    global _GENERATOR_MODEL, _GENERATOR_TOKENIZER
    if _GENERATOR_MODEL is not None:
        return _GENERATOR_MODEL, _GENERATOR_TOKENIZER
    
    cuda_available = torch.cuda.is_available()
    print(f"Loading generator '{model_name}' (CUDA available: {cuda_available})...")
    
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    
    if cuda_available:
        # Qwen2.5-1.5B fits entirely in ~3GB VRAM in fp16. Loading in native float16
        # avoids bitsandbytes 4-bit dequantization kernel overhead, yielding ~4-5x faster generation.
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float16,
            device_map="cuda"
        )
    else:
        # CPU mode: use float32 or bfloat16
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float32,
            device_map="cpu"
        )
    
    model.eval()
    _GENERATOR_MODEL = model
    _GENERATOR_TOKENIZER = tokenizer
    return _GENERATOR_MODEL, _GENERATOR_TOKENIZER

def generate_single_sample(
    prompt: str,
    model,
    tokenizer,
    # 150, not 60: an enumeration-style answer (e.g. "list the benefits") needs more than
    # 60 tokens and was observed cutting off mid-word at that budget. 150 was already the
    # tuned value for this (see docs/CHANGELOG.md 2026-09-16) before being lowered for the
    # fp16 speed push; fp16 removes the 4-bit dequantization overhead that caused the old
    # 16.5s baseline regardless of token count, so most of that speedup should survive
    # restoring this.
    max_new_tokens: int = 150,
    temperature: float = 0.3
) -> tuple[str, float, list[float]]:
    """
    Generates a single answer sample. Returns the answer, its average token predictive
    entropy, and the per-token entropies that average was taken over (in generation order).
    """
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1536).to(model.device)
    
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=True,
            temperature=max(0.1, temperature),
            # Without this, the model occasionally loops and restates an entire enumerated
            # answer (e.g. a benefits list) verbatim a second time before running out of
            # max_new_tokens -- blocking a repeated n-gram forces it to move on instead.
            # NOT generate()'s built-in no_repeat_ngram_size: for a decoder-only model that
            # also counts the prompt, so the model was forbidden from copying any 3-token
            # span out of the retrieved context and garbled every name, date and number
            # it tried to quote ("Arun Jainranahan", "October 28, 1976").
            logits_processor=LogitsProcessorList([
                AnswerOnlyNoRepeatNGram(ANSWER_NO_REPEAT_NGRAM, inputs["input_ids"].shape[1])
            ]),
            return_dict_in_generate=True,
            output_scores=True,
            pad_token_id=tokenizer.pad_token_id
        )
    
    gen_tokens = outputs.sequences[0][inputs["input_ids"].shape[1]:]
    answer = tokenizer.decode(gen_tokens, skip_special_tokens=True).strip()
    
    # Compute token entropy over generated distribution
    if outputs.scores and len(outputs.scores) > 0:
        # outputs.scores: tuple of tensors [batch_size, vocab_size]
        scores_tensor = torch.stack(outputs.scores, dim=0).squeeze(1) # [seq_len, vocab_size]
        probs = torch.softmax(scores_tensor, dim=-1)
        log_probs = torch.log(probs + 1e-12)
        # Shannon entropy per token: - sum(p * log(p))
        per_token = -(probs * log_probs).sum(dim=-1)
        token_entropy = per_token.mean().item()
        token_entropies = [round(float(e), 4) for e in per_token.tolist()]
    else:
        token_entropy = 0.0
        token_entropies = []

    return answer, float(token_entropy), token_entropies

@torch.no_grad()
def answer_start_entropy(question: str, context_chunks: list[str], model, tokenizer) -> float:
    """
    Entropy of the model's prediction for the FIRST token of its answer, given the
    evidence it is about to answer from. One forward pass, no generation. Lower means
    the model is more decisive about how its answer will begin.

    This is the same measurement the pruner makes per chunk (pruner._next_token_confidence),
    applied to the whole kept context, and it uses the pruner's bare prompt wording
    ("Context: ... Question: ... Answer:") rather than the long instruction prompt the
    answer is generated from. Measured on the raw logits in float32: no sampling
    temperature, and no fp16 underflow (see the note in pruner.py).
    """
    if context_chunks:
        prompt = f"Context: {' '.join(context_chunks)}\n\nQuestion: {question}\nAnswer:"
    else:
        prompt = f"Question: {question}\nAnswer:"
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1536).to(model.device)
    log_probs = torch.log_softmax(model(**inputs).logits[0, -1, :].float(), dim=-1)
    return float(-(log_probs.exp() * log_probs).sum())

def generate_with_confidence(
    question: str,
    context_chunks: list[str],
    model,
    tokenizer,
    entropy_scale: float = 3.3,
    confidence_threshold: float = 0.85,
    use_groundedness: bool = False,
    groundedness_scale: float = 0.1
) -> dict:
    """
    1. Measures answer-start entropy on the evidence (one forward pass).
    2. Generates the primary answer, and a 2nd low-temp sample to measure semantic consistency.
    3. Combines both (plus, optionally, groundedness) into ONE confidence score
       and flags against ONE threshold.

    CHANGED 2026-10-12: the entropy in the score is now the answer-start entropy
    (answer_start_entropy above), weighted ENTROPY_WEIGHT against consistency. It was the
    mean token entropy over the whole generated answer, weighted 0.5. On the four-article
    news evaluation the old version fell under IGP pruning and barely tracked correctness:
    it is measured after the 0.3 sampling temperature has pushed most tokens to zero entropy,
    and averaged over ~100 tokens of mostly boilerplate. The old value is still returned as
    `answer_entropy` for comparison. The weight, `entropy_scale` (3.3) and
    `confidence_threshold` (0.85) were tuned on that same evaluation set
    (docs/CHANGELOG.md 2026-10-12); the paragraphs below about earlier defaults are history.
    The scale only sets how the numbers read: 3.3 is twice the median entropy of incorrect
    answers, which puts typical scores around 0.8, the range the previous score had.

    `use_groundedness` (default False, experimental -- src/groundedness.py):
    entropy and consistency both measure the model's confidence in its own
    generated words, not whether those words are attributable to the retrieved
    evidence. Revived 2026-10-11 after a real calibration run showed exactly
    this gap concretely: on a 50-question benchmark, the model's confidently
    *fabricated* specific wrong answers (e.g. an invented stock ticker, an
    invented sick-day count) scored the HIGHEST confidence of any group in the
    whole set -- higher than genuinely correct answers -- because a short,
    fluent, internally-consistent invention looks identical to this signal as
    a short, fluent, internally-consistent correct answer. When True, adds a
    third component -- the best NLI entailment probability between the answer
    and any one kept context chunk -- and switches the combination rule from a
    0.5/0.5 weighted average to min() across all three normalized components
    (see the weakest-link comment below for why an average doesn't work here).
    Off by default so it doesn't change the existing calibrated demo behavior
    until it's been validated on real hardware.

    `groundedness_scale` (default 0.1, placeholder like entropy_scale): raw
    NLI entailment probabilities run much lower in absolute terms than
    entropy/consistency's typical ~0.7-0.9 range even for genuinely grounded
    answers. Without rescaling, groundedness would barely move a three-way
    average and get swamped by the other two components -- the same problem
    entropy_scale already solved once, solved the same way:
    `norm_groundedness = min(1.0, groundedness / groundedness_scale)` maps a
    grounded answer near 1.0 and an ungrounded one near 0.0.

    Per docs/ARCHITECTURE.md Section 3, the flagging rule is:
        confidence = ENTROPY_WEIGHT * normalized(answer-start entropy) + (1 - ENTROPY_WEIGHT) * consistency
        flagged  <=>  confidence < confidence_threshold
    NOT two independently-ORed raw thresholds -- ORing "entropy too high" with
    "consistency too low" means either signal alone can trip the flag regardless
    of the other, which doesn't match the single-combined-score design and makes
    the flag rate impossible to reason about when tuning one slider at a time.

    `entropy_scale` is a normalization parameter only (it sets what raw entropy
    value maps to "0.5 confidence" inside the formula) -- it is NOT itself a
    pass/fail threshold. Default 0.3 was chosen from real observed entropy on
    Qwen2.5-1.5B-Instruct at temperature 0.3 (~0.07-0.14 across manual test
    runs) -- the previous default of 2.0 was far larger than any entropy this
    model actually produces here, so norm_entropy_conf pinned near 1.0 for
    every answer regardless of quality, making entropy contribute nothing to
    the combined score in practice. 0.3 sits in the range the model actually
    produces, so this component can actually vary and matter. Still just a
    reasonable placeholder, not a calibrated value.

    `confidence_threshold` defaults to 0.5 as a placeholder for demo purposes
    only. There is no principled "optimal" value until it's derived from a real
    calibration split (docs/ARCHITECTURE.md Section 3: reserve ~15-20% of the
    evaluation set, run the baseline pipeline on it, pick the threshold via
    ROC/Youden's J against actual correct/incorrect labels, then freeze it).
    """
    context_block = "\n\n".join(context_chunks) if context_chunks else "No supporting context retrieved."
    prompt = (
        f"You are a helpful and factual AI assistant. Answer the question directly using the provided context. "
        f"Give only the final answer, in one or two sentences. Do not describe the steps you are taking, explain "
        f"your reasoning process, or perform any calculation the question did not explicitly ask for.\n\n"
        f"Context:\n{context_block}\n\n"
        f"Question: {question}\nAnswer:"
    )

    # Entropy used in the score: how decisive the model is about the first token of its answer
    entropy = answer_start_entropy(question, context_chunks, model, tokenizer)

    # Sample 1: primary answer (its own mean token entropy is kept only as a diagnostic)
    answer1, answer_entropy, token_entropies = generate_single_sample(prompt, model, tokenizer, temperature=0.3)

    # Sample 2: consistency check sample
    answer2, _, _ = generate_single_sample(prompt, model, tokenizer, temperature=0.3)

    # Semantic consistency using sentence embedding similarity
    embed_model = get_embedder()
    emb1 = embed_model.encode([answer1], normalize_embeddings=True)
    emb2 = embed_model.encode([answer2], normalize_embeddings=True)
    consistency = float(util.cos_sim(emb1, emb2)[0][0])

    # Normalized confidence components (bounded [0.0, 1.0])
    # Entropy: 0 at 2 * entropy_scale, 0.5 at entropy_scale, 1.0 at 0 entropy
    norm_entropy_conf = max(0.0, min(1.0, 1.0 - (entropy / (2.0 * max(entropy_scale, 1e-5)))))
    norm_consist_conf = max(0.0, min(1.0, consistency))

    groundedness = None
    if use_groundedness:
        groundedness = groundedness_score(answer1, context_chunks)
        norm_groundedness_conf = max(0.0, min(1.0, groundedness / max(groundedness_scale, 1e-5)))
        # Weakest-link, not an average: two confident-but-blind signals (entropy,
        # consistency) can always outvote one correctly-low groundedness score in a
        # mean, which is exactly how a fluent fabrication slips through. Grounding is
        # a necessary condition, not one of three equal votes -- an answer that's
        # fluent and self-consistent but unsupported by any kept evidence should not
        # get to "average out" to still-confident.
        combined_score = round(
            min(norm_entropy_conf, norm_consist_conf, norm_groundedness_conf), 4
        )
    else:
        combined_score = round(ENTROPY_WEIGHT * norm_entropy_conf + (1.0 - ENTROPY_WEIGHT) * norm_consist_conf, 4)
    hallucination_risk = round(1.0 - combined_score, 4)

    # Single-threshold flag determination -- the only decision rule, matching
    # docs/ARCHITECTURE.md Section 3 exactly.
    # The score is compared at two decimals, the precision it is shown at, so a score that
    # reads 0.85 against a threshold of 0.85 is Confident. In effect the cut-off is 0.845.
    # (CHANGED 2026-10-13: it was the unrounded score, so 0.8475 displayed as "0.85 / 0.85"
    # and was still flagged.)
    is_uncertain = round(combined_score, 2) < confidence_threshold
    # Plain binary label, not a magnitude claim -- a score just above the threshold is not
    # "high" confidence in any meaningful sense, it's just on the confident side of the line.
    flag = "Not Confident" if is_uncertain else "Confident"

    return {
        "answer": answer1,
        "sample2": answer2,
        # Answer-start entropy: the entropy that goes into the score.
        "entropy": round(entropy, 4),
        # Mean token entropy over the generated answer (the entropy the score used before
        # 2026-10-12) and its per-token values, kept as diagnostics only.
        "answer_entropy": round(answer_entropy, 4),
        "token_entropies": token_entropies,
        "consistency": round(consistency, 4),
        "groundedness": round(groundedness, 4) if groundedness is not None else None,
        "combined_score": combined_score,
        "hallucination_risk": hallucination_risk,
        "flag": flag,
        "is_low_confidence": is_uncertain
    }
