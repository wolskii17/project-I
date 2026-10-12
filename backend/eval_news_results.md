# News-article calibration results

**Corpus**: 1 news article(s) published after the model's training cutoff (chennai_metro), one chunk per paragraph, indexed together.  
**Settings**: top_k=10, keep_k=3, entropy_scale=0.16, groundedness_scale=0.1.  
**Model**: Qwen2.5-1.5B-Instruct, fp16.

Answerable questions are judged by keyword match against the gold answer. For unanswerable questions a refusal counts as correct only if it does not also assert a specific answer. 81 answers carry a hand-assigned outcome (`data/eval/eval_news_manual_labels.json`), the rest use the automatic judge. *Hedged* means the answer asserts a specific value first and then says the text does not give one, counted as incorrect.

## What the model did

| Condition | Questions | Correct | Wrong | False refusal | Correct refusal | Hedged | Fabrication | Accuracy (answerable) | Refusal rate (unanswerable) | Total wrong | Evidence kept | Context words | s/question |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline, all | 100 | 57 | 3 | 0 | 11 | 3 | 26 | 0.95 | 0.28 | 32 | 1.00 | 691 | 11.0 |
| baseline, post-cutoff facts only | 100 | 57 | 3 | 0 | 11 | 3 | 26 | 0.95 | 0.28 | 32 | 1.00 | 691 | 11.0 |
| pruned, all | 100 | 56 | 3 | 1 | 18 | 4 | 18 | 0.93 | 0.45 | 26 | 0.93 | 199 | 10.4 |
| pruned, post-cutoff facts only | 100 | 56 | 3 | 1 | 18 | 4 | 18 | 0.93 | 0.45 | 26 | 0.93 | 199 | 10.4 |
| baseline, chennai_metro | 100 | 57 | 3 | 0 | 11 | 3 | 26 | 0.95 | 0.28 | 32 | 1.00 | 691 | 11.0 |
| pruned, chennai_metro | 100 | 56 | 3 | 1 | 18 | 4 | 18 | 0.93 | 0.45 | 26 | 0.93 | 199 | 10.4 |

## Mean scores by outcome (baseline)

| Outcome | n | Entropy | Consistency | Groundedness | 2-component score | 3-component score |
|---|---|---|---|---|---|---|
| correct | 57 | 0.0998 | 0.8836 | 0.4998 | 0.7859 | 0.5120 |
| wrong | 3 | 0.2033 | 0.9120 | 0.6364 | 0.6384 | 0.3648 |
| correct_abstain | 11 | 0.1191 | 0.9102 | 0.3867 | 0.7690 | 0.4180 |
| hedged | 3 | 0.1566 | 0.8971 | 0.0450 | 0.7039 | 0.3179 |
| fabrication | 26 | 0.1231 | 0.8737 | 0.2961 | 0.7445 | 0.3331 |

## How well each signal separates right from wrong (baseline, all questions, in-sample)

| Signal | AUC vs correctness | AUC, post-cutoff facts only | Youden threshold | TPR | FPR | AUC vs answerability |
|---|---|---|---|---|---|---|
| entropy+consistency (current default) | 0.6535 | 0.6535 | 0.6768 | 0.94 | 0.59 | 0.5938 |
| entropy+consistency+groundedness (min) | 0.6668 | 0.6668 | 0.4922 | 0.66 | 0.25 | 0.6550 |
| entropy alone, whole answer (negated) | 0.6517 | 0.6517 | -0.1625 | 0.97 | 0.56 | 0.6096 |
| entropy alone, first 5 tokens (negated) | 0.6517 | 0.6517 | -0.1625 | 0.97 | 0.56 | 0.6096 |
| entropy alone, first 10 tokens (negated) | 0.6517 | 0.6517 | -0.1625 | 0.97 | 0.56 | 0.6096 |
| entropy alone, first 20 tokens (negated) | 0.6517 | 0.6517 | -0.1625 | 0.97 | 0.56 | 0.6096 |
| consistency alone | 0.5409 | 0.5409 | 0.9026 | 0.53 | 0.41 | 0.5071 |
| groundedness alone | 0.6301 | 0.6301 | 0.8718 | 0.43 | 0.19 | 0.6550 |

## Mean scores by outcome (pruned)

| Outcome | n | Entropy | Consistency | Groundedness | 2-component score | 3-component score |
|---|---|---|---|---|---|---|
| correct | 56 | 0.1064 | 0.8978 | 0.5205 | 0.7827 | 0.5300 |
| wrong | 3 | 0.1346 | 0.8011 | 0.6611 | 0.6902 | 0.5405 |
| false_abstain | 1 | 0.1430 | 0.9317 | 0.8729 | 0.7424 | 0.5531 |
| correct_abstain | 18 | 0.1316 | 0.9036 | 0.2921 | 0.7461 | 0.2856 |
| hedged | 4 | 0.1442 | 0.9264 | 0.0161 | 0.7378 | 0.1608 |
| fabrication | 18 | 0.1230 | 0.8504 | 0.1679 | 0.7331 | 0.3482 |

## How well each signal separates right from wrong (pruned, all questions, in-sample)

| Signal | AUC vs correctness | AUC, post-cutoff facts only | Youden threshold | TPR | FPR | AUC vs answerability |
|---|---|---|---|---|---|---|
| entropy+consistency (current default) | 0.6429 | 0.6429 | 0.7804 | 0.54 | 0.23 | 0.6417 |
| entropy+consistency+groundedness (min) | 0.6266 | 0.6266 | 0.1560 | 0.85 | 0.58 | 0.7498 |
| entropy alone, whole answer (negated) | 0.5925 | 0.5925 | -0.1072 | 0.51 | 0.31 | 0.6400 |
| entropy alone, first 5 tokens (negated) | 0.5925 | 0.5925 | -0.1072 | 0.51 | 0.31 | 0.6400 |
| entropy alone, first 10 tokens (negated) | 0.5925 | 0.5925 | -0.1072 | 0.51 | 0.31 | 0.6400 |
| entropy alone, first 20 tokens (negated) | 0.5925 | 0.5925 | -0.1072 | 0.51 | 0.31 | 0.6400 |
| consistency alone | 0.6554 | 0.6554 | 0.8959 | 0.73 | 0.42 | 0.5850 |
| groundedness alone | 0.6723 | 0.6723 | 0.1583 | 0.57 | 0.27 | 0.7538 |

## Flag rate on the held-out test split, baseline vs pruned

The threshold is picked by Youden's J on the calibration split (every 5th question) of the baseline run only, then applied unchanged to both conditions on the remaining questions.

| Score | Threshold | Condition | Test questions | Flag rate | Wrong answers caught | Correct answers flagged |
|---|---|---|---|---|---|---|
| score_2c | frozen (0.8200) | baseline | 80 | 0.70 | 19/26 | 37/54 |
| score_2c | frozen (0.8200) | pruned | 80 | 0.74 | 18/22 | 41/58 |
| score_2c | calibrated (0.6681) | baseline | 80 | 0.15 | 9/26 | 3/54 |
| score_2c | calibrated (0.6681) | pruned | 80 | 0.14 | 7/22 | 4/58 |
| score_3c | frozen (0.8200) | baseline | 80 | 0.94 | 26/26 | 49/54 |
| score_3c | frozen (0.8200) | pruned | 80 | 0.97 | 22/22 | 56/58 |
| score_3c | calibrated (0.5197) | baseline | 80 | 0.49 | 18/26 | 21/54 |
| score_3c | calibrated (0.5197) | pruned | 80 | 0.49 | 13/22 | 26/58 |
