# News evaluation: is it which chunks, or how many?

The 288 questions of the four-article news evaluation, answered from three different contexts. The baseline and IGP columns are the saved runs of `eval_news_calibration.py`; the middle column was collected by `eval_news_sim3.py` with the same index, question order and sampling seed per question. Answerable questions are judged by the same keyword match against the gold answer. Answers to unanswerable questions were read and labelled by hand, by one reader who knew the condition (`data/eval/eval_news_sim3_manual_labels.json` for the middle column).

| | Baseline: all 10 retrieved chunks | Top 3 by similarity (no pruning) | Top 3 by Information Gain Pruning |
|---|---|---|---|
| Answerable: correct (of 178) | 165 | 149 | 165 |
| Answerable: wrong | 8 | 20 | 10 |
| Answerable: declined although the answer is in the articles | 5 | 9 | 3 |
| Unanswerable: correctly declined (of 110) | 39 | 52 | 51 |
| Unanswerable: invented an answer | 64 | 49 | 51 |
| Unanswerable: stated an answer, then said the text does not give one | 7 | 9 | 8 |
| **Total wrong answers (of 288)** | **84** | **87** | **72** |
| Answer paragraph in the context (answerable) | 177 of 178 | 154 of 178 | 169 of 178 |
| Words of context (mean) | 671 | 204 | 198 |
| Confidence score (mean) | 0.781 | 0.769 | 0.788 |
| Flagged Not Confident (score below 0.85) | 66% | 66% | 58% |
| Seconds per question (mean) | 10.9 | 9.2 | 10.3 |

## Paired comparisons

For each pair of conditions: the questions answered correctly in the second and not the first (fixed), the reverse (broken), and an exact two-sided McNemar test on those.

| Comparison | Questions | Fixed | Broken | p |
|---|---|---|---|---|
| Similarity top 3 → IGP top 3 | all | 35 | 20 | 0.058 |
| Similarity top 3 → IGP top 3 | answerable | 20 | 4 | 0.002 |
| Similarity top 3 → IGP top 3 | unanswerable | 15 | 16 | 1.000 |
| All 10 → similarity top 3 | all | 25 | 28 | 0.784 |
| All 10 → similarity top 3 | answerable | 5 | 21 | 0.002 |
| All 10 → similarity top 3 | unanswerable | 20 | 7 | 0.019 |
| All 10 → IGP top 3 | all | 28 | 16 | 0.096 |
| All 10 → IGP top 3 | answerable | 8 | 8 | 1.000 |
| All 10 → IGP top 3 | unanswerable | 20 | 8 | 0.036 |
