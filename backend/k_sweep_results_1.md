# IEEE Access Sensitivity Analysis: Scaling Bounds for $k_{\text{retrieve}}$ and $k_{\text{keep}}$

**Corpus Statistics:** Total Index Chunks $N = 36$ | Mean Chunk Size $L_{\text{chunk}} = 60.1$ words.
Architectural invariant enforced: $1 \le k_{\text{keep}} \le k_{\text{retrieve}} \le N$.

## Table I: Retrieval Candidate Pool Sensitivity ($k_{\text{retrieve}}$)
Evaluates the fraction of ground truth evidence recovered as candidate pool size $k_{\text{retrieve}}$ varies relative to total corpus $N$.

| Candidate $k_{\text{retrieve}}$ | Retrieval Ratio $\rho = k/N$ | Hits / 30 | Recall@k |
| :---: | :---: | :---: | :---: |
| 1 | 2.8% | 25 / 30 | 0.8333 (83.3%) |
| 2 | 5.6% | 25 / 30 | 0.8333 (83.3%) |
| 3 | 8.3% | 27 / 30 | 0.9000 (90.0%) |
| 5 | 13.9% | 28 / 30 | 0.9333 (93.3%) |
| 7 | 19.4% | 28 / 30 | 0.9333 (93.3%) |
| 10 | 27.8% | 30 / 30 | 1.0000 (100.0%) |
| 15 | 41.7% | 30 / 30 | 1.0000 (100.0%) |
| 20 | 55.6% | 30 / 30 | 1.0000 (100.0%) |
| 25 | 69.4% | 30 / 30 | 1.0000 (100.0%) |
| 30 | 83.3% | 30 / 30 | 1.0000 (100.0%) |
| 36 | 100.0% | 30 / 30 | 1.0000 (100.0%) |

**Selected $k_{\text{retrieve}}^* = 10$** (Retrieval recall plateaus at 100.0% while restricting candidate pool to 27.8% of total corpus).

## Table II: Pruned Context Budget Sensitivity ($k_{\text{keep}}$)
Evaluates model groundedness, predictive entropy, and inference latency as context budget is pruned down from $k_{\text{retrieve}}^* = 10$.

| $k_{\text{keep}}$ | Context Load (words) | Compression ($k_{\text{keep}}/k_{\text{ret}}$) | Ans Conf. | Unans Conf. | $\Delta_{\text{sep}}$ | Entropy | Consist. | Type I (FN) | Detect (TP) | Acc | Latency |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | ~60 | 10% | 0.792 | 0.759 | 0.033 | 0.114 | 0.914 | 46.7% | 85.0% | 66.0% | 7.23s |
| 2 | ~120 | 20% | 0.784 | 0.748 | 0.036 | 0.120 | 0.914 | 66.7% | 80.0% | 52.0% | 6.00s |
| 3 | ~180 | 30% | 0.813 | 0.751 | 0.062 | 0.106 | 0.907 | 50.0% | 70.0% | 58.0% | 6.04s |
| 5 | ~300 | 50% | 0.818 | 0.765 | 0.053 | 0.108 | 0.932 | 53.3% | 70.0% | 56.0% | 6.17s |