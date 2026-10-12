# Follow-up confidence measures on the four-article news set

288 questions, each run without and with pruning. Measured on the saved runs of `eval_news_calibration.py`; no answers were regenerated.

Share of answers actually correct, baseline to pruned: all 0.708 to 0.750, answerable 0.927 to 0.927, unanswerable 0.355 to 0.464.


## 1. Answer-start decisiveness (higher = more decisive)

| Measure | Questions | Mean, baseline | Mean, pruned | Change (t) | Pruned higher on | AUC vs correctness (baseline / pruned) | Held-out flag rate (baseline / pruned) |
|---|---|---|---|---|---|---|---|
| Answer-start decisiveness, generator's prompt (primary) | all | -1.630 | -1.597 | +0.0329 (t = +1.2) | 55% | 0.556 / 0.619 | 69% / 70% |
| Answer-start decisiveness, generator's prompt (primary) | answerable | -1.464 | -1.442 | +0.0224 (t = +0.8) | 54% | 0.556 / 0.619 | 69% / 70% |
| Answer-start decisiveness, generator's prompt (primary) | unanswerable | -1.897 | -1.847 | +0.0500 (t = +0.9) | 56% | 0.556 / 0.619 | 69% / 70% |
| Context information gain, generator's prompt (primary) | all | +1.197 | +1.230 | +0.0329 (t = +1.2) | 55% | 0.568 / 0.610 | 48% / 46% |
| Context information gain, generator's prompt (primary) | answerable | +1.437 | +1.460 | +0.0224 (t = +0.8) | 54% | 0.568 / 0.610 | 48% / 46% |
| Context information gain, generator's prompt (primary) | unanswerable | +0.808 | +0.858 | +0.0500 (t = +0.9) | 56% | 0.568 / 0.610 | 48% / 46% |
| Answer-start decisiveness, pruner's prompt wording (sensitivity check) | all | -1.751 | -1.679 | +0.0713 (t = +2.2) | 60% | 0.600 / 0.592 | 55% / 51% |
| Answer-start decisiveness, pruner's prompt wording (sensitivity check) | answerable | -1.412 | -1.324 | +0.0874 (t = +2.6) | 62% | 0.600 / 0.592 | 55% / 51% |
| Answer-start decisiveness, pruner's prompt wording (sensitivity check) | unanswerable | -2.299 | -2.254 | +0.0453 (t = +0.7) | 58% | 0.600 / 0.592 | 55% / 51% |
| Context information gain, pruner's prompt wording (sensitivity check) | all | +2.318 | +2.389 | +0.0713 (t = +2.2) | 60% | 0.655 / 0.647 | 83% / 77% |
| Context information gain, pruner's prompt wording (sensitivity check) | answerable | +2.759 | +2.846 | +0.0874 (t = +2.6) | 62% | 0.655 / 0.647 | 83% / 77% |
| Context information gain, pruner's prompt wording (sensitivity check) | unanswerable | +1.604 | +1.649 | +0.0453 (t = +0.7) | 58% | 0.655 / 0.647 | 83% / 77% |
| Original score (entropy + consistency), for reference | all | +0.770 | +0.756 | -0.0146 (t = -2.2) | 42% | 0.571 / 0.571 | 45% / 54% |
| Original score (entropy + consistency), for reference | answerable | +0.785 | +0.768 | -0.0166 (t = -2.1) | 40% | 0.571 / 0.571 | 45% / 54% |
| Original score (entropy + consistency), for reference | unanswerable | +0.746 | +0.735 | -0.0113 (t = -1.0) | 45% | 0.571 / 0.571 | 45% / 54% |

## 2. Trained probe (output = predicted probability the answer is correct)

| Measure | Questions | Mean, baseline | Mean, pruned | Change (t) | Pruned higher on | AUC vs correctness (baseline / pruned) | Held-out flag rate (baseline / pruned) |
|---|---|---|---|---|---|---|---|
| Probe using the generator's prompt (primary) | all | +0.708 | +0.703 | -0.0044 (t = -0.8) | 48% | 0.538 / 0.616 | 34% / 31% |
| Probe using the generator's prompt (primary) | answerable | +0.722 | +0.718 | -0.0045 (t = -0.6) | 50% | 0.538 / 0.616 | 34% / 31% |
| Probe using the generator's prompt (primary) | unanswerable | +0.685 | +0.680 | -0.0043 (t = -0.4) | 45% | 0.538 / 0.616 | 34% / 31% |
| Probe using the pruner's prompt wording (sensitivity check) | all | +0.708 | +0.709 | +0.0014 (t = +0.2) | 56% | 0.630 / 0.662 | 31% / 31% |
| Probe using the pruner's prompt wording (sensitivity check) | answerable | +0.752 | +0.754 | +0.0022 (t = +0.3) | 58% | 0.630 / 0.662 | 31% / 31% |
| Probe using the pruner's prompt wording (sensitivity check) | unanswerable | +0.637 | +0.637 | +0.0000 (t = +0.0) | 51% | 0.630 / 0.662 | 31% / 31% |

Probe weights on standardised features (fit on all baseline runs, for reading only):

- Probe using the generator's prompt (primary): token entropy -0.14, consistency +0.25, answer-start decisiveness +0.07, context information gain +0.12
- Probe using the pruner's prompt wording (sensitivity check): token entropy -0.06, consistency +0.25, answer-start decisiveness -0.05, context information gain +0.60

Held-out flag rate: threshold picked by Youden's J on the calibration split of the baseline run, applied unchanged to both conditions on the test split. |t| above about 2 is statistically significant; several measures are compared here, so a single t near 2 is weak evidence.
