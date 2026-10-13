# Time per pipeline stage and peak GPU memory

Means over 24 questions (every 12th question of the news evaluation), RTX 3050 Ti 4 GB, Qwen2.5-1.5B-Instruct in fp16. Generation is the confidence reading plus two sampled answers of up to 150 tokens each. Pruning is paid only in the IGP column. Collected by `eval_stage_timing.py`.

| | All 10 chunks | Top 3 by similarity | Top 3 by IGP |
|---|---|---|---|
| Retrieval (s) | 0.007 | 0.007 | 0.007 |
| Pruning (s) | 0 | 0 | 0.94 |
| Generation and confidence (s) | 9.51 | 8.16 | 7.80 |
| **Total (s)** | **9.52** | **8.16** | **8.75** |
| Context given to the generator (tokens) | 970 | 296 | 298 |
| Context given to the generator (words) | 675 | 204 | 199 |
| Tokens generated (two answers) | 216 | 205 | 193 |
| Peak GPU memory during generation (MB) | 3431 | 3393 | 3392 |

Model weights alone occupy 3039 MB. Peak memory is what PyTorch allocated, which is lower than the figure `nvidia-smi` shows for the whole process.
