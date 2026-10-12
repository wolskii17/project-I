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

## 3. The adopted score: weight x answer-start entropy part + (1 - weight) x consistency

Pruner's prompt wording, entropy scale 1.66. The pipeline uses weight 0.7 and threshold 0.67. The weight was chosen by looking at this table, i.e. on the same questions it is reported on.

| Weight on entropy | Mean, baseline | Mean, pruned | Change (t), all 288 | Pruned higher on | AUC vs correctness (baseline / pruned) | Held-out flag rate (baseline / pruned) |
|---|---|---|---|---|---|---|
| 0.0 | 0.888 | 0.888 | -0.0005 (t = -0.1) | 54% | 0.586 / 0.631 | 22% / 21% |
| 0.1 | 0.848 | 0.850 | +0.0014 (t = +0.2) | 54% | 0.610 / 0.644 | 41% / 34% |
| 0.2 | 0.809 | 0.812 | +0.0033 (t = +0.5) | 57% | 0.617 / 0.644 | 67% / 59% |
| 0.3 | 0.769 | 0.774 | +0.0052 (t = +0.9) | 57% | 0.618 / 0.631 | 74% / 66% |
| 0.4 | 0.729 | 0.736 | +0.0071 (t = +1.2) | 59% | 0.615 / 0.621 | 71% / 62% |
| 0.5 | 0.689 | 0.698 | +0.0090 (t = +1.5) | 58% | 0.611 / 0.614 | 63% / 58% |
| 0.6 | 0.650 | 0.661 | +0.0109 (t = +1.8) | 58% | 0.610 / 0.607 | 57% / 53% |
| 0.7 (adopted) | 0.610 | 0.623 | +0.0128 (t = +1.9) | 60% | 0.608 / 0.604 | 56% / 53% |
| 0.8 | 0.570 | 0.585 | +0.0147 (t = +2.0) | 60% | 0.606 / 0.599 | 56% / 52% |
| 0.9 | 0.530 | 0.547 | +0.0166 (t = +2.1) | 60% | 0.602 / 0.598 | 55% / 52% |
| 1.0 | 0.491 | 0.509 | +0.0186 (t = +2.1) | 56% | 0.598 / 0.591 | 55% / 51% |

At the adopted weight and the pipeline's threshold of 0.67, on the 229 test-split questions: baseline: flagged 56%, wrong answers caught 42/64, correct answers flagged 86/165; pruned: flagged 53%, wrong answers caught 39/57, correct answers flagged 83/172.

Calibrate-then-test check (formula and weight chosen on four fifths of the questions, rise measured on the other fifth, 40 random splits):

- Chosen for separating right from wrong on the baseline (the goal the threshold calibration uses): answer-start entropy, pruner's wording, weight 0.3 (44% of splits); answer-start entropy, pruner's wording, weight 0.2 (30% of splits); answer-start entropy, pruner's wording, weight 0.1 (6% of splits). Rise on the unseen questions: t = +0.71 (range +0.2 to +1.3), pruned higher on 57%.
- Chosen for largest rise under pruning: answer-start entropy, pruner's wording, weight 1.0 (65% of splits); answer-start entropy, pruner's wording, weight 0.9 (12% of splits); answer-start entropy, generator's prompt, weight 1.0 (9% of splits). Rise on the unseen questions: t = +1.21 (range +0.2 to +2.1), pruned higher on 56%.

Held-out flag rate: threshold picked by Youden's J on the calibration split of the baseline run, applied unchanged to both conditions on the test split. |t| above about 2 is statistically significant; several measures are compared here, so a single t near 2 is weak evidence.
