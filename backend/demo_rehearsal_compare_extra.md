# Demo rehearsal

Every answer drawn for each candidate question, unseeded, on the live index. For answerable questions the verdict is the automatic keyword judge of `eval_news_calibration.py`, which counts an answer correct when the gold phrase appears anywhere in it, even after a wrong opening. Unanswerable questions get no automatic verdict: that judge miscounts answers that state a value and then decline, so those rows have to be read. The counts from reading them are in `docs/SETUP_AND_TESTING.md` §4c.

## eval

### breakfast_scheme:A21: What was the cost of the first phase of the Chief Minister's Breakfast Scheme?

Gold answer: Rs 33.56 crore

**baseline** (697 words of context, entropy 1.39): 6 correct of 6 answers. Score 0.827 to 0.841, Not Confident on 3 of 3 runs. 5 of 6 counted answers finish.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information can be extracted from the given context, which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a cost o |
| 1 | second | correct | To determine the cost of the first phase of the Chief Minister's Breakfast Scheme, we need to look at the information provided in the context. According to the text, the first phase of the scheme covered about 1.14 lakh children in 1,545 schools at a cost of Rs 33.56 crore. Therefore, the cost of the first phase of this scheme w |
| 2 | shown | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information can be extracted directly from the given text, which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a  |
| 2 | second | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information can be extracted from the given context, which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a cost o |
| 3 | shown | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information can be extracted directly from the given context, which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at |
| 3 | second | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information can be extracted directly from the given context, which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at |

**pruned** (208 words of context, entropy 0.94): 6 correct of 6 answers. Score 0.877 to 0.891, Not Confident on 0 of 3 runs. 4 of 6 counted answers finish.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the given context, the cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information is mentioned in the passage where it states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 5 |
| 1 | second | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information is derived from the given context which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a cost of Rs 33 |
| 2 | shown | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. According to the given context, this amount was spent on covering about 1. 14 lakh children in 1, 545 schools during the initial launch of the scheme on May 7, 2022. This information is derived directly from the text provided, which states  |
| 2 | second | correct | According to the given context, the cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information is stated in the passage where it mentions "the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a cost of Rs 33. 5 6 crore." The context also provides details abou |
| 3 | shown | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information is derived from the given context, which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a cost of Rs 3 |
| 3 | second | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. According to the given context, this amount was spent on covering about 1. 14 lakh children in 1, 545 schools during the initial launch of the scheme on May 7, 2022. This information is highlighted in the text stating "the programme's first |

### breakfast_scheme:A23: On which anniversary of his government did Stalin announce the breakfast scheme?

Gold answer: The first anniversary

**baseline** (719 words of context, entropy 1.21): 6 correct of 6 answers. Score 0.840 to 0.859, Not Confident on 2 of 3 runs. 2 of 6 counted answers finish.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the anniversary of Stalin's government when the breakfast scheme was announced, we need to identify the specific date mentioned in the given context. According to the information provided: "The programme was launched that September, with a rotating menu including upma, kichadi, pongal and, on some days, rava or semi |
| 1 | second | correct | To determine the anniversary of Stalin's government that announced the breakfast scheme, I'll follow these steps: 1. Identify the key information about the breakfast scheme. 2. Find the date associated with the announcement. 3. Determine the number of years since that date. Step 1: Key information about the breakfast scheme - Th |
| 2 | shown | correct | To determine the anniversary of Stalin's government when the breakfast scheme was announced, we need to identify the date mentioned in the context. According to the text, Stalin announced the scheme on May 7, 2022, on the first anniversary of his government. Therefore, the correct answer is: Stalin announced the breakfast scheme |
| 2 | second | correct | To determine the anniversary of Stalin's government when the breakfast scheme was announced, I'll follow these steps: 1. Identify the key information about the announcement. 2. Determine the date associated with the announcement. 3. Calculate the number of years between the announcement and the present (as per the given context) |
| 3 | shown | correct | To determine the anniversary of Stalin's government that announced the breakfast scheme, I'll analyze the given information: 1. The text mentions that the scheme was "introduced" on May 7, 2022. 2. It states that this announcement was made on the "first anniversary of his government." Therefore, Stalin announced the breakfast sc |
| 3 | second | correct | To determine the anniversary of Stalin's government that announced the breakfast scheme, I'll analyze the given information: 1. The text mentions that the scheme was "introduced" by Stalin on May 7, 2022. 2. It states that the scheme was "announced by Stalin on May 7, [the] first anniversary of his government." From these statem |

**pruned** (218 words of context, entropy 0.47): 6 correct of 6 answers. Score 0.921 to 0.928, Not Confident on 0 of 3 runs. 1 of 6 counted answers finish.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the correct answer, I will follow these logical steps: 1. Identify the key information needed - the date of announcement. 2. Scan through the given text for relevant dates related to Stalin's announcements. 3. Extract the specific date mentioned for this particular event. After carefully examining the provided conte |
| 1 | second | correct | To determine the correct answer, I will analyze the given information step-by-step: 1. The context mentions that the Chief Minister's Breakfast Scheme was announced by Stalin. 2. It states that this announcement occurred "on the first anniversary of his government". 3. The date mentioned is May 7, 2022. Based on these details, t |
| 2 | shown | correct | To determine the correct answer, I'll analyze the given information step-by-step: 1. The passage mentions that the Chief Minister's Breakfast Scheme was announced on May 7, 2022. 2. It states that this announcement was made "on the first anniversary of his government." Therefore, based on the information provided, the correct an |
| 2 | second | correct | To determine the correct answer, I will analyze the given information step-by-step: 1. The context mentions that the Chief Minister's Breakfast Scheme was announced by Stalin. 2. It states that this announcement occurred "on the first anniversary of his government". 3. We need to find out what year this happened. From the text,  |
| 3 | shown | correct | To determine the correct answer, I'll follow these logical steps: 1. Identify the key information needed - the announcement date of the breakfast scheme. 2. Scan through the given text for relevant dates and announcements. 3. Locate the specific mention of the announcement date related to the breakfast scheme. After carefully ex |
| 3 | second | correct | To determine the correct answer, I'll analyze the given information step-by-step: 1. The context mentions that the Chief Minister's Breakfast Scheme was announced by Stalin. 2. It states that this announcement occurred "on the first anniversary of his government". 3. We need to identify the specific date mentioned in relation to |

