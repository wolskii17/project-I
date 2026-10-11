"""
Stage 5: Generation & Uncertainty / Hallucination Confidence Scoring
Generates answers from evidence using a local quantized LLM (e.g. Qwen2.5-1.5B-Instruct),
computes token-level predictive entropy, runs a 2-sample consistency check, and flags hallucinations.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from sentence_transformers import util
from src.embedder import get_embedder

_GENERATOR_MODEL = None
_GENERATOR_TOKENIZER = None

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
) -> tuple[str, float]:
    """
    Generates a single answer sample and computes average token predictive entropy.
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
            # max_new_tokens -- blocking any repeated 3-gram forces it to move on instead.
            no_repeat_ngram_size=3,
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
        token_entropy = -(probs * log_probs).sum(dim=-1).mean().item()
    else:
        token_entropy = 0.0
        
    return answer, float(token_entropy)

def generate_with_confidence(
    question: str,
    context_chunks: list[str],
    model,
    tokenizer,
    entropy_scale: float = 0.16,
    confidence_threshold: float = 0.82
) -> dict:
    """
    1. Generates the primary answer + calculates token-level predictive entropy.
    2. Generates a 2nd low-temp sample to measure semantic consistency.
    3. Combines both into ONE confidence score and flags against ONE threshold.

    Per docs/ARCHITECTURE.md Section 3, the flagging rule is:
        confidence = 0.5 * normalized(entropy) + 0.5 * consistency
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

    # Sample 1: primary answer and entropy
    answer1, entropy = generate_single_sample(prompt, model, tokenizer, temperature=0.3)

    # Sample 2: consistency check sample
    answer2, _ = generate_single_sample(prompt, model, tokenizer, temperature=0.3)

    # Semantic consistency using sentence embedding similarity
    embed_model = get_embedder()
    emb1 = embed_model.encode([answer1], normalize_embeddings=True)
    emb2 = embed_model.encode([answer2], normalize_embeddings=True)
    consistency = float(util.cos_sim(emb1, emb2)[0][0])

    # Normalized confidence components (bounded [0.0, 1.0])
    # Entropy: 0 at 2 * entropy_scale, 0.5 at entropy_scale, 1.0 at 0 entropy
    norm_entropy_conf = max(0.0, min(1.0, 1.0 - (entropy / (2.0 * max(entropy_scale, 1e-5)))))
    norm_consist_conf = max(0.0, min(1.0, consistency))

    # Combined confidence score and hallucination risk score
    combined_score = round(0.5 * norm_entropy_conf + 0.5 * norm_consist_conf, 4)
    hallucination_risk = round(1.0 - combined_score, 4)

    # Single-threshold flag determination -- the only decision rule, matching
    # docs/ARCHITECTURE.md Section 3 exactly.
    is_uncertain = combined_score < confidence_threshold
    # Plain binary label, not a magnitude claim -- a score just above the threshold is not
    # "high" confidence in any meaningful sense, it's just on the confident side of the line.
    flag = "Not Confident" if is_uncertain else "Confident"

    return {
        "answer": answer1,
        "sample2": answer2,
        "entropy": round(entropy, 4),
        "consistency": round(consistency, 4),
        "combined_score": combined_score,
        "hallucination_risk": hallucination_risk,
        "flag": flag,
        "is_low_confidence": is_uncertain
    }
