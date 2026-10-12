# News-article calibration results

**Corpus**: 4 news article(s) published after the model's training cutoff (chennai_metro, breakfast_scheme, cricket_t20i, sitharaman_investment), one chunk per paragraph, indexed together.  
**Settings**: top_k=10, keep_k=3, entropy_scale=0.16, groundedness_scale=0.1.  
**Model**: Qwen2.5-1.5B-Instruct, fp16.

Answerable questions are judged by keyword match against the gold answer. For unanswerable questions a refusal counts as correct only if it does not also assert a specific answer. 221 answers carry a hand-assigned outcome (`data/eval/eval_news_multi_manual_labels.json`), the rest use the automatic judge. *Hedged* means the answer asserts a specific value first and then says the text does not give one, counted as incorrect.

## What the model did

| Condition | Questions | Correct | Wrong | False refusal | Correct refusal | Hedged | Fabrication | Accuracy (answerable) | Refusal rate (unanswerable) | Total wrong | Evidence kept | Context words | s/question |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline, all | 288 | 165 | 8 | 5 | 39 | 7 | 64 | 0.93 | 0.35 | 84 | 0.99 | 671 | 10.9 |
| baseline, post-cutoff facts only | 252 | 130 | 7 | 5 | 39 | 7 | 64 | 0.92 | 0.35 | 83 | 0.99 | 672 | 11.1 |
| pruned, all | 288 | 165 | 10 | 3 | 51 | 8 | 51 | 0.93 | 0.46 | 72 | 0.95 | 198 | 10.3 |
| pruned, post-cutoff facts only | 252 | 131 | 8 | 3 | 51 | 8 | 51 | 0.92 | 0.46 | 70 | 0.95 | 197 | 10.5 |
| baseline, chennai_metro | 100 | 57 | 3 | 0 | 12 | 3 | 25 | 0.95 | 0.30 | 31 | 1.00 | 683 | 10.7 |
| pruned, chennai_metro | 100 | 56 | 3 | 1 | 21 | 3 | 16 | 0.93 | 0.53 | 23 | 0.93 | 199 | 10.2 |
| baseline, breakfast_scheme | 84 | 51 | 2 | 1 | 16 | 0 | 14 | 0.94 | 0.53 | 17 | 1.00 | 681 | 11.3 |
| pruned, breakfast_scheme | 84 | 50 | 3 | 1 | 16 | 1 | 13 | 0.93 | 0.53 | 18 | 0.93 | 204 | 10.4 |
| baseline, cricket_t20i | 53 | 29 | 3 | 1 | 4 | 2 | 14 | 0.88 | 0.20 | 20 | 1.00 | 619 | 11.0 |
| pruned, cricket_t20i | 53 | 32 | 1 | 0 | 5 | 3 | 12 | 0.97 | 0.25 | 16 | 1.00 | 180 | 10.5 |
| baseline, sitharaman_investment | 51 | 28 | 0 | 3 | 7 | 2 | 11 | 0.90 | 0.35 | 16 | 0.97 | 688 | 10.6 |
| pruned, sitharaman_investment | 51 | 27 | 3 | 1 | 9 | 1 | 10 | 0.87 | 0.45 | 15 | 0.97 | 207 | 10.5 |

## Mean scores by outcome (baseline)

| Outcome | n | Entropy | Consistency | Groundedness | 2-component score | 3-component score |
|---|---|---|---|---|---|---|
| correct | 165 | 0.1019 | 0.8948 | 0.4752 | 0.7882 | 0.5123 |
| wrong | 8 | 0.1130 | 0.9279 | 0.3880 | 0.7874 | 0.5262 |
| false_abstain | 5 | 0.1470 | 0.8152 | 0.2687 | 0.6779 | 0.2934 |
| correct_abstain | 39 | 0.1381 | 0.8992 | 0.2413 | 0.7338 | 0.3205 |
| hedged | 7 | 0.1361 | 0.9153 | 0.1620 | 0.7450 | 0.2650 |
| fabrication | 64 | 0.1134 | 0.8623 | 0.3093 | 0.7540 | 0.4014 |

## How well each signal separates right from wrong (baseline, all questions, in-sample)

| Signal | AUC vs correctness | AUC, post-cutoff facts only | Youden threshold | TPR | FPR | AUC vs answerability |
|---|---|---|---|---|---|---|
| entropy+consistency (current default) | 0.5705 | 0.5473 | 0.7670 | 0.59 | 0.44 | 0.6337 |
| entropy+consistency+groundedness (min) | 0.5751 | 0.5684 | 0.4922 | 0.61 | 0.43 | 0.6502 |
| entropy alone, whole answer (negated) | 0.5481 | 0.5255 | -0.0686 | 0.21 | 0.11 | 0.6432 |
| entropy alone, first 5 tokens (negated) | 0.4940 | 0.4957 | -0.1023 | 0.44 | 0.40 | 0.5329 |
| entropy alone, first 10 tokens (negated) | 0.4843 | 0.4852 | -0.1922 | 0.89 | 0.80 | 0.5177 |
| entropy alone, first 20 tokens (negated) | 0.5257 | 0.5162 | -0.1744 | 0.93 | 0.81 | 0.5431 |
| consistency alone | 0.5865 | 0.5663 | 0.9069 | 0.54 | 0.38 | 0.5654 |
| groundedness alone | 0.5892 | 0.5795 | 0.8180 | 0.35 | 0.18 | 0.6474 |

## Mean scores by outcome (pruned)

| Outcome | n | Entropy | Consistency | Groundedness | 2-component score | 3-component score |
|---|---|---|---|---|---|---|
| correct | 165 | 0.1137 | 0.8988 | 0.4758 | 0.7718 | 0.4749 |
| wrong | 10 | 0.1198 | 0.8365 | 0.4740 | 0.7310 | 0.5269 |
| false_abstain | 3 | 0.1226 | 0.7942 | 0.3054 | 0.7055 | 0.3287 |
| correct_abstain | 51 | 0.1371 | 0.8933 | 0.2421 | 0.7324 | 0.2384 |
| hedged | 8 | 0.1439 | 0.8932 | 0.2228 | 0.7218 | 0.2235 |
| fabrication | 51 | 0.1222 | 0.8610 | 0.3442 | 0.7395 | 0.4535 |

## How well each signal separates right from wrong (pruned, all questions, in-sample)

| Signal | AUC vs correctness | AUC, post-cutoff facts only | Youden threshold | TPR | FPR | AUC vs answerability |
|---|---|---|---|---|---|---|
| entropy+consistency (current default) | 0.5707 | 0.5492 | 0.7753 | 0.48 | 0.32 | 0.6045 |
| entropy+consistency+groundedness (min) | 0.4760 | 0.4702 | 0.8106 | 0.05 | 0.01 | 0.6461 |
| entropy alone, whole answer (negated) | 0.5231 | 0.4977 | -0.1406 | 0.73 | 0.62 | 0.6112 |
| entropy alone, first 5 tokens (negated) | 0.5989 | 0.5787 | -0.1575 | 0.70 | 0.50 | 0.6264 |
| entropy alone, first 10 tokens (negated) | 0.5892 | 0.5717 | -0.1357 | 0.70 | 0.54 | 0.6169 |
| entropy alone, first 20 tokens (negated) | 0.6206 | 0.6040 | -0.1147 | 0.73 | 0.43 | 0.6114 |
| consistency alone | 0.6312 | 0.6254 | 0.8942 | 0.67 | 0.44 | 0.5670 |
| groundedness alone | 0.5331 | 0.5329 | 0.8238 | 0.34 | 0.22 | 0.6548 |

## Flag rate on the held-out test split, baseline vs pruned

The threshold is picked by Youden's J on the calibration split (every 5th question) of the baseline run only, then applied unchanged to both conditions on the remaining questions.

| Score | Threshold | Condition | Test questions | Flag rate | Wrong answers caught | Correct answers flagged |
|---|---|---|---|---|---|---|
| score_2c | frozen (0.8200) | baseline | 229 | 0.66 | 45/64 | 107/165 |
| score_2c | frozen (0.8200) | pruned | 229 | 0.77 | 47/57 | 130/172 |
| score_2c | calibrated (0.7670) | baseline | 229 | 0.45 | 35/64 | 68/165 |
| score_2c | calibrated (0.7670) | pruned | 229 | 0.54 | 36/57 | 87/172 |
| score_3c | frozen (0.8200) | baseline | 229 | 0.92 | 63/64 | 148/165 |
| score_3c | frozen (0.8200) | pruned | 229 | 0.96 | 56/57 | 164/172 |
| score_3c | calibrated (0.4316) | baseline | 229 | 0.41 | 31/64 | 63/165 |
| score_3c | calibrated (0.4316) | pruned | 229 | 0.44 | 23/57 | 78/172 |
