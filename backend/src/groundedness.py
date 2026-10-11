"""
Optional third confidence component: groundedness / attribution check.

Token entropy and 2-sample consistency (src/generator.py) measure how sure
the model is of its own generated words -- they cannot tell a fluent,
confidently-wrong answer drawn from the model's own pretrained knowledge
apart from one properly grounded in the retrieved evidence. This was found
2026-09-13: neither baseline nor treatment flagged "what is the capital of
Australia?" as low-confidence when answered fluently and correctly from
parametric knowledge, with irrelevant job-posting chunks as the retrieved
"evidence" -- the signal has no way to notice the evidence didn't matter.

This module adds a direct attribution check via a small NLI (natural
language inference) model: does any one of the kept context chunks actually
entail the generated answer? This is a different, complementary kind of
signal from entropy/consistency, not a replacement -- see
generate_with_confidence()'s `use_groundedness` flag in generator.py, which
keeps it off by default so it can be evaluated before changing the
default demo behavior.
"""

import re
import numpy as np
from sentence_transformers import CrossEncoder

_NLI_MODEL = None
_NLI_MODEL_NAME = "cross-encoder/nli-deberta-v3-xsmall"

# Confirmed label order for this model: index 0 = contradiction, 1 = entailment, 2 = neutral.
_ENTAILMENT_INDEX = 1


def get_nli_model(model_name: str = _NLI_MODEL_NAME):
    """Loads and caches the NLI cross-encoder (~71M params, small next to the 1.5B generator)."""
    global _NLI_MODEL
    if _NLI_MODEL is not None:
        return _NLI_MODEL
    _NLI_MODEL = CrossEncoder(model_name)
    return _NLI_MODEL


def extract_primary_claim(answer: str, max_sentences: int = 2, max_chars: int = 400) -> str:
    """
    Returns just the model's direct answer claim, discarding the rambling
    self-justification Qwen2.5-1.5B-Instruct habitually appends after it.

    Found necessary 2026-09-14: scoring the *whole* generated answer against
    context inflated groundedness on a wrong answer (0.0106 -> 0.6722 across
    two otherwise-similar runs of the same "capital of Australia" question)
    because the model's follow-up reasoning paraphrases the retrieved chunks
    almost verbatim ("The Eiffel Tower is located in Paris, France...") even
    when the headline claim ("The capital of Australia is Canberra") is not
    supported by anything retrieved. NLI scores the text it's given, not the
    text that matters -- so give it only the claim.

    First attempt used only the first line, which fixed that but broke the
    opposite way: a real run answered a *correct* question with a bare
    fragment first ("INR14,03,046 per annum", no subject or verb) and put
    the well-formed restatement on the next sentence ("The full-time CTC
    salary ... is indeed INR14,03,046 per annum."). NLI cross-encoders don't
    score fragments the way they score full sentences, so the bare-fragment
    hypothesis scored low even though the number is verbatim in the kept
    evidence -- a false "ungrounded" flag on a genuinely correct answer.

    Current heuristic: the first `max_sentences` sentences (default 2),
    split on sentence-ending punctuation rather than line breaks -- this
    reliably includes a terse-answer-then-restatement pattern while still
    stopping before the numbered-list reasoning that caused the original
    contamination (that list consistently starts at sentence 3+ in observed
    real generations). `max_chars` is a safety cap in case an early
    "sentence" runs on with no punctuation. Still a heuristic, not a parser
    of model intent -- there is no guarantee a future model's output shape
    won't need a third revision of this rule.
    """
    text = answer.strip()
    if not text:
        return text
    flat = re.sub(r'\s+', ' ', text)  # sentence boundaries, not line breaks, are what matters here
    sentences = re.split(r'(?<=[.!?])\s+', flat)
    claim = " ".join(s for s in sentences[:max_sentences] if s).strip()
    if len(claim) > max_chars:
        claim = claim[:max_chars].strip()
    return claim if claim else text


def groundedness_score(answer: str, context_chunks: list[str]) -> float:
    """
    Returns the best entailment probability (0.0-1.0) found for the primary
    claim in `answer` (see extract_primary_claim()) against any single chunk
    in `context_chunks`.

    Checked per-chunk and reduced with max(), not by concatenating all
    chunks into one premise: the answer only needs support from *some* of
    the retrieved evidence (e.g. one relevant chunk among several kept
    chunks), and NLI cross-encoders have a limited input window that a
    concatenated multi-chunk context could exceed.

    Returns 0.0 if there is no context at all or the answer is empty --
    an answer cannot be grounded in nothing.
    """
    if not context_chunks or not answer.strip():
        return 0.0

    claim = extract_primary_claim(answer)
    model = get_nli_model()
    pairs = [(chunk, claim) for chunk in context_chunks]
    logits = model.predict(pairs)  # shape [n_chunks, 3]
    logits = np.asarray(logits)
    exp = np.exp(logits - logits.max(axis=-1, keepdims=True))  # numerically stable softmax
    probs = exp / exp.sum(axis=-1, keepdims=True)
    entailment_probs = probs[:, _ENTAILMENT_INDEX]
    return float(entailment_probs.max())
