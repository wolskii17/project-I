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
        try:
            quant_config = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_compute_dtype=torch.float16,
                bnb_4bit_use_double_quant=True,
                bnb_4bit_quant_type="nf4"
            )
            model = AutoModelForCausalLM.from_pretrained(
                model_name,
                quantization_config=quant_config,
                device_map="auto"
            )
        except Exception as e:
            print(f"4-bit quantization failed ({e}), loading with torch.float16...")
            model = AutoModelForCausalLM.from_pretrained(
                model_name,
                torch_dtype=torch.float16,
                device_map="auto"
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
    entropy_threshold: float = 2.0,
    consistency_threshold: float = 0.85
) -> dict:
    """
    1. Generates the primary answer + calculates token-level predictive entropy.
    2. Generates a 2nd low-temp sample to measure semantic consistency.
    3. Flags whether the answer has high confidence or potential hallucination.
    """
    context_block = "\n\n".join(context_chunks) if context_chunks else "No supporting context retrieved."
    prompt = (
        f"You are a helpful and factual AI assistant. Answer the question directly using the provided context.\n\n"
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
    # Entropy: 0 at 2 * threshold, 0.5 at threshold, 1.0 at 0 entropy
    norm_entropy_conf = max(0.0, min(1.0, 1.0 - (entropy / (2.0 * max(entropy_threshold, 1e-5)))))
    norm_consist_conf = max(0.0, min(1.0, consistency))
    
    # Combined confidence score and hallucination risk score
    combined_score = round(0.5 * norm_entropy_conf + 0.5 * norm_consist_conf, 4)
    hallucination_risk = round(1.0 - combined_score, 4)

    # Flag determination
    is_uncertain = (entropy > entropy_threshold) or (consistency < consistency_threshold)
    flag = "⚠️ LOW CONFIDENCE — possible hallucination" if is_uncertain else "✅ HIGH CONFIDENCE"
    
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
