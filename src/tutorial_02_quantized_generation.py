"""
Week 1-2 tutorial exercise: load a small LLM in 4-bit quantization and
generate text on the RTX 3050 Ti (4GB VRAM). This is the mechanic that
stage 5 of the real pipeline (Section 4 of PROJECT_HANDOFF.md) will use,
and that the Information Gain Pruning scoring step also depends on.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

MODEL_NAME = "Qwen/Qwen2.5-1.5B-Instruct"

quant_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float16,
)

print(f"Loading {MODEL_NAME} in 4-bit...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    quantization_config=quant_config,
    device_map="auto",
)

print(f"VRAM used after load: {torch.cuda.memory_allocated() / 1024**3:.2f} GB")

messages = [
    {"role": "user", "content": "In one sentence, what is retrieval-augmented generation?"}
]
prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

with torch.no_grad():
    output = model.generate(
        **inputs,
        max_new_tokens=60,
        do_sample=False,
    )

response = tokenizer.decode(output[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)
print(f"\nModel response:\n{response}")
print(f"\nPeak VRAM used: {torch.cuda.max_memory_allocated() / 1024**3:.2f} GB")
