# Confidence score on the 50-question synthetic set (out-of-sample check)

Pipeline defaults, top_k=7, keep_k=3, threshold 0.85. None of the score's settings were chosen on this set. Labels here are answerable / unanswerable, not correct / incorrect.

| Questions | Measure | Baseline | Pruned | Change (t) | Pruned higher on |
|---|---|---|---|---|---|
| all (50) | combined_score | 0.763 | 0.774 | +0.0109 (t = +1.2) | 56% |
| all (50) | entropy | 1.972 | 1.863 | -0.1085 (t = -1.4) | 44% |
| all (50) | consistency | 0.908 | 0.906 | -0.0019 (t = -0.1) | 48% |
| all (50) | flagged | 74% | 62% | -0.1200 (t = -1.8) | 6% |
| answerable (30) | combined_score | 0.826 | 0.838 | +0.0119 (t = +1.1) | 57% |
| answerable (30) | entropy | 1.347 | 1.283 | -0.0637 (t = -0.7) | 47% |
| answerable (30) | consistency | 0.897 | 0.914 | +0.0172 (t = +0.8) | 53% |
| answerable (30) | flagged | 57% | 40% | -0.1667 (t = -1.5) | 10% |
| unanswerable (20) | combined_score | 0.669 | 0.678 | +0.0094 (t = +0.6) | 55% |
| unanswerable (20) | entropy | 2.909 | 2.733 | -0.1757 (t = -1.2) | 40% |
| unanswerable (20) | consistency | 0.925 | 0.895 | -0.0307 (t = -1.5) | 40% |
| unanswerable (20) | flagged | 100% | 95% | -0.0500 (t = -1.0) | 0% |

`entropy` is the entropy inside the score (lower is more confident). `flagged` is the share marked Not Confident.

| Condition | AUC of the score, answerable vs unanswerable | AUC of the previous entropy (whole answer), same task |
|---|---|---|
| baseline | 0.923 | 0.757 |
| pruned | 0.912 | 0.787 |
