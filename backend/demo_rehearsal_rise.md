# Demo rehearsal

Every answer drawn for each candidate question, unseeded, on the live index. For answerable questions the verdict is the automatic keyword judge of `eval_news_calibration.py`, which counts an answer correct when the gold phrase appears anywhere in it, even after a wrong opening. Unanswerable questions get no automatic verdict: that judge miscounts answers that state a value and then decline, so those rows have to be read. The counts from reading them are in `docs/SETUP_AND_TESTING.md` §4c.

## Answerable, score rises under pruning (entropy part up by 0.03 or more)

### chennai_metro:A53: For which two cities did Vijay ask for reconsideration of Metro proposals?

Gold answer: Coimbatore and Madurai

**baseline** (711 words of context, entropy 2.71): 4 correct of 4 answers. Score 0.684 to 0.702, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine which two cities Vijay asked for reconsideration of Metro proposals, we need to analyze the information provided in the text. According to the passage, Vijay presented a list of demands during their meeting with Prime Minister Modi, which included: - Reconsideration of Metro proposals for Coimbatore and Madurai Ther |
| 1 | second | correct | To determine which two cities Vijay asked for reconsideration of Metro proposals, we need to analyze the information provided in the text. According to the passage, during the meeting, Vijay also presented a list of demands to the PM, including approval of Chennai Metro phase 3 and the Cauvery-Godavari river linking project. Add |
| 2 | shown | correct | To determine which two cities Vijay asked for reconsideration of Metro proposals, we need to carefully analyze the information provided in the text. According to the passage, during the meeting with Prime Minister Narendra Modi, Vijay presented a list of demands including "reconsideration of Metro proposals for Coimbatore and Ma |
| 2 | second | correct | To determine the two cities Vijay asked for reconsideration of Metro proposals, we need to analyze the information provided in the text. According to the passage, during his interaction with Prime Minister Narendra Modi, Vijay presented a substantial list of demands, including "reconsideration of Metro proposals for Coimbatore a |

**pruned** (196 words of context, entropy 1.33): 4 correct of 4 answers. Score 0.823 to 0.848, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Chennai and Coimbatore Vijay asked for reconsideration of Metro proposals for Chennai and Coimbatore. According to the given context, during his meeting with Prime Minister Narendra Modi, Vijay presented a list of demands that included "reconsideration of Metro proposals for Coimbatore and Madurai". This indicates that Vijay spe |
| 1 | second | correct | Chennai and Coimbatore Vijay asked for reconsideration of Metro proposals for Chennai and Coimbatore. This information is derived from the given context where it states that "reconsideration of Metro proposals for Coimbatore and Madurai" were mentioned among the demands presented during the meeting with Prime Minister Narendra M |
| 2 | shown | correct | Chennai and Coimbatore Vijay asked for reconsideration of Metro proposals for Chennai and Coimbatore. According to the given context, during his meeting with Prime Minister Narendra Modi, Vijay presented a list of demands that included "reconsideration of Metro proposals for Coimbatore". This indicates that Vijay specifically re |
| 2 | second | correct | Based on the given context, Vijay asked for reconsideration of Metro proposals for Coimbatore and Madurai. This can be inferred from the statement "reconsideration of Metro proposals for CoimBATORE and MadURAI" mentioned in the text. |

### chennai_metro:A58: With which two cities did Vijay want high-speed corridors connecting Chennai?

Gold answer: Coimbatore and Kanyakumari

**baseline** (692 words of context, entropy 3.89): 4 correct of 4 answers. Score 0.551 to 0.584, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the two cities Vijay wanted high-speed corridors connecting Chennai, we need to analyze the information provided in the text. According to the passage, Vijay proposed the creation of high-speed corridors connecting Chennai with Coimbatore and Kanyakumari. Therefore, the two cities Vijay wanted high speed corridors c |
| 1 | second | correct | To determine the two cities Vijay wanted high-speed corridors connecting Chennai, we need to analyze the information provided in the text. According to the passage, Vijay proposed the creation of high-speed corridors connecting Chennai with Coimbatore and Kanyakumari. Therefore, the answer is: Chennai and Coimbatore, along with  |
| 2 | shown | correct | To determine the two cities Vijay wanted high-speed corridors connecting Chennai, we need to analyze the information provided in the text. According to the passage, Vijay proposed the creation of high-speed corridors connecting Chennai with Coimbatore and Kanyakumari. Therefore, the two cities Vijay wanted highspeed corridors co |
| 2 | second | correct | To determine the two cities Vijay wanted high-speed corridors connecting Chennai, we need to analyze the information provided in the text. According to the passage, Vijay proposed the creation of high-speed corridors connecting Chennai with Coimbatore and Kanyakumari. Therefore, the two cities Vijay wanted high speed corridors c |

**pruned** (232 words of context, entropy 2.67): 4 correct of 4 answers. Score 0.693 to 0.700, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine which two cities Vijay wanted high-speed corridors connecting Chennai, we need to analyze the information provided in the given text. According to the passage, Vijay requested the creation of high-speed corridors connecting Chennai with both Coimbatore and Kanyakumari. Therefore, the two cities Vijay wanted high-spe |
| 1 | second | correct | To determine which two cities Vijay wanted high-speed corridors connecting Chennai, we need to analyze the information provided about Vijay's demands during the meeting with Narendra Modi. According to the given text, Vijay requested the approval of Chennai Metro Phase III and the consideration of Metro proposals for Coimbatore  |
| 2 | shown | correct | To determine which two cities Vijay wanted high-speed corridors connecting Chennai, we need to analyze the information given about Vijay's demands. According to the text, Vijay requested the creation of high-speed corridors connecting Chennai with both Coimbatore and Kanyakumari. Therefore, the two cities Vijay wanted high-speed |
| 2 | second | correct | Based on the information provided, Vijay wanted high-speed corridors connecting Chennai with both Coimbatore and Kanyakumari. This can be inferred from the statement in the text: "high-speed corridors connecting Chennai with Coimbatore and Kanyakumarai". Therefore, the correct answer is: Coimbatore and Kanyakumri. These were the |

### breakfast_scheme:A04: To which classes was the free breakfast programme extended?

Gold answer: Classes 6 to 8

**baseline** (666 words of context, entropy 1.97): 8 correct of 8 answers. Score 0.708 to 0.787, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The free breakfast programme was extended to students from Classes 6 to 8. This information can be extracted from the text "With this, about 15.30 lakh children have joined the welfare programme that began four years ago with primary school students. Vijay launched the expanded Perunthalaivar Kamarajar Breakfast Scheme at the Ch |
| 1 | second | correct | The free breakfast programme was extended to cover students from Classes 6 to 8. This information can be extracted from the given text, specifically the statement "With this, about 15. 30 lakh children have joined the welfare programme that began four years ago with primary school students. Vijay launched the expanded Perunthala |
| 2 | shown | correct | The free breakfast programme was extended to students from Classes 6 to 8. According to the passage, "With this, about 15. 30 lakh children have joined the welfare programme that began four years ago with primary school students. Vijay launched the expanded Perunthalaivar Kamarajar Breakfast Scheme at the Chennai Middle School i |
| 2 | second | correct | The free breakfast programme was extended to students from Classes 6 to 8. This information can be extracted from the last sentence of the given text, which states "With this, about 15.30 lakh children have joined the welfare programme that began four years ago with primary school students. Vijay launched the expanded Perunthala |
| 3 | shown | correct | The free breakfast programme was extended to students from Classes 6 to 8. This information can be extracted from the text "With this, about 15.30 lakh children have joined the welfare programme that began four years ago with primary school students. Vijay launched the expanded Perunthalaivar Kamarajar Breakfast Scheme at the Ch |
| 3 | second | correct | The free breakfast programme was extended to students from Classes 6 to 8. This information can be extracted from the last sentence of the given text, which states "With this, about 15. 30 lakh children have joined the welfare programme that began four years ago with primary school students. Vijay launched the expanded Perunthal |
| 4 | shown | correct | The free breakfast programme was extended to students from Classes 6 to 8. This information can be extracted from the last sentence of the given text, which states "With this, about 15. 30 lakh children have joined the welfare programme that began four years ago with primary school students. Vijay launched the expanded Perunthal |
| 4 | second | correct | The free breakfast programme was extended to students from Classes 6 to 8 in government and government-aided schools. According to the passage, the chief minister announced the expansion of the program to cover students in these grades, bringing the number of beneficiaries to approximately 15. 3 million children. This extension  |

**pruned** (194 words of context, entropy 0.91): 8 correct of 8 answers. Score 0.825 to 0.883, Not Confident on 1 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The free breakfast programme was extended to students in Classes 6 to 8. According to the article, "The latest move will bring students of classes 6 to 8 in its fold, adding another 15 lakh children to the programme." This indicates that the extension includes students from these two grades, bringing the coverage up to all three |
| 1 | second | correct | The free breakfast programme was extended to students in Classes 6 to 8. This information is derived from the statement "The latest move will bring students of classes 6 to 8 in its fold". Based on this sentence, we can conclude that the programme was expanded to cover students from these specific grade levels. |
| 2 | shown | correct | The free breakfast programme was extended to students in Classes 6 to 8. According to the article, "The latest move will bring students of classes 6 to 8 in its fold". This means that the program initially covered students from Classes 1 to 5 but now includes students from Classes 6 to 8. The expansion adds another 15 lakh child |
| 2 | second | correct | The free breakfast programme was extended to students from Classes 6 to 8. This information is derived from the text stating "The latest move will bring students of classes 6 to 8 in its fold". |
| 3 | shown | correct | The free breakfast programme was extended to students from Classes 6 to 8. According to the article, "The latest move will bring students of classes 6 to 8 in its fold". This means that the program initially included students from Classes 1 to 5, but now it includes students from Classes 6 to 9 (which is effectively Classes 6 to |
| 3 | second | correct | The free breakfast programme was extended to students in Classes 6 to 8. According to the article, "The latest move will bring students of classes 6 to 8 in its fold". This means that the programme is now covering students in these three grades, expanding it beyond what was previously offered to students in Classes 1 to 5. The e |
| 4 | shown | correct | The free breakfast programme was extended to students of Classes 6 to 8. This information is derived from the statement "The latest move will bring students of classes 6 to 8 in its fold". The full extent of the program's coverage can be seen in the following sentence: "With this, about 15.30 lakh children have joined the welfar |
| 4 | second | correct | The free breakfast programme was extended to students in Classes 6 to 8. According to the article, the Tamil Nadu Chief Minister C Joseph Vijay on Tuesday expanded the state's free breakfast programme to include students from Classes 6 to 8 in government and government-aided schools in the scheme. This brings the number of stude |

### breakfast_scheme:A13: Across how many schools will students in Classes 1 to 8 receive breakfast after the expansion?

Gold answer: 44,984

**baseline** (697 words of context, entropy 2.27): 4 correct of 4 answers. Score 0.730 to 0.734, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the information provided, approximately 34. 64 lakh students in Classes 1 to 8 across 44, 984 government and government-aided schools will receive breakfast after the expansion. This includes both new additions and existing schools included in the program. The expansion aims to cover more than 7, 537 additional scho |
| 1 | second | correct | According to the information provided, approximately 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast after the expansion. This includes both new schools and existing ones that have received the program. The expansion aims to cover more than 15 million students ac |
| 2 | shown | correct | According to the information provided, approximately 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast after the expansion. This includes both newly included classes (Classes 6 to 8) and those already part of the program (Classes 1 to 5). The expansion aims to cove |
| 2 | second | correct | According to the information provided, approximately 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast after the expansion. This includes both newly included students (Classes 6 to 8) and those already benefiting from the program (Classes 1 to 5). The expansion aim |

**pruned** (194 words of context, entropy 1.23): 4 correct of 4 answers. Score 0.854 to 0.864, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the information provided, approximately 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast after the expansion. This includes both primary and secondary students, starting from Class 1 up to Class 8. The expansion targets these specific grades due to th |
| 1 | second | correct | According to the information provided, approximately 34. 64 lakh students in Classes 1 to 8 across 44, 984 government and government-aided schools will receive breakfast after the expansion. This includes both primary and secondary school students. The expansion also allocates Rs 724 crore for the program. |
| 2 | shown | correct | According to the information provided, approximately 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast after the expansion. This includes both primary and secondary school students. |
| 2 | second | correct | According to the information provided, approximately 34. 64 lakh students in Classes 1 to 8 across 44, 984 government and government-aided schools will receive breakfast after the expansion. This is based on the statement that "about 34. 64 lakhs students in Classes 1 to 7 across 44, 978 government and government-aided schools"  |

### breakfast_scheme:A30: What had coverage of Classes 1 to 5 under the breakfast scheme more recently reached?

Gold answer: About 19.34 lakh students

**baseline** (697 words of context, entropy 2.01): 8 correct of 8 answers. Score 0.664 to 0.767, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the state government, the expansion covers 19.34 lakh students across 34,987 government and government-aided schools. This represents a significant increase over the initial coverage of 1.14 lakh children in 1,545 schools in 2022. The program has seen substantial growth in recent years, expanding to cover more stude |
| 1 | second | correct | According to the information provided, the coverage of Classes 1 to 5 under the breakfast scheme had reached approximately 19.34 lakh students. This figure represents the most recent update mentioned in the text regarding the extent of the scheme's implementation. The passage indicates that by the time of the last update (in Aug |
| 2 | shown | correct | According to the information provided, the coverage of Classes 1 to 5 under the breakfast scheme had reached approximately 19.34 lakh students by the time the latest expansion took place. This occurred by the end of 2025, following several expansions of the program to cover additional types of schools and age groups. The most re |
| 2 | second | correct | According to the state government, the expansion covers 19.34 lakh students across 34,987 government and government-aided schools. This represents a significant increase over the initial coverage of 1.14 lakh children in 2022, reflecting the ongoing growth and expansion of the program aimed at improving educational outcomes thro |
| 3 | shown | correct | According to the state government, the expansion covers 19.34 lakh students across 34,987 government and government-aided schools. This represents an increase from the previous coverage of about 15.30 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools, which was achieved through the recent expa |
| 3 | second | correct | According to the information provided, the coverage of Classes 1 to 5 under the breakfast scheme had reached approximately 19.34 lakh students. This figure represents the most recent update given in the text, which states "By then, the government said 17.53 lakh children across 34,987 schools were covered." However, the exact da |
| 4 | shown | correct | According to the information provided, the coverage of Classes 1 to 5 under the breakfast scheme had reached approximately 19.34 lakh students as of the most recent update mentioned (August 2025). This figure represents a significant increase from the initial coverage of around 1.14 lakh students in 2022. The expansion efforts c |
| 4 | second | correct | According to the state government, the expansion covers 19.34 lakh students across 34,987 government and government-aided schools. This information indicates that the coverage of Classes 1 to 5 under the breakfast scheme had more recently reached approximately 19.34 lakh (or 19.34 million) students. The exact figure mentioned in |

**pruned** (198 words of context, entropy 0.99): 8 correct of 8 answers. Score 0.880 to 0.886, Not Confident on 0 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the information provided, coverage of Classes 1 to 5 under the breakfast scheme has reached approximately 19.34 lakh students. This was mentioned in the text stating "More recently, coverage of Classes 1 to Class 5 had reached about 19.34 lakh" students. |
| 1 | second | correct | According to the information provided, coverage of Classes 1 to 5 under the breakfast scheme has reached approximately 19.34 lakh students. This was mentioned in the text stating "By then, the government said 17.53 lakh children across 34,987 schools were covered." However, it is noted that more recently, coverage of Classes 1 t |
| 2 | shown | correct | According to the information provided, coverage of Classes 1 to 5 under the breakfast scheme has reached approximately 19.34 lakh students. This figure is mentioned towards the end of the text when discussing the expansion of the scheme to cover students from Classes 6 to 8. The passage indicates that until recently, the coverag |
| 2 | second | correct | According to the information provided, coverage of Classes 1 to 5 under the breakfast scheme has reached approximately 19.34 lakh students. This figure was mentioned earlier when discussing the expansion of the scheme to cover students from Classes 6 to 8 in addition to those already included in Classes 1 to 5. The article also  |
| 3 | shown | correct | According to the information provided, the coverage of Classes 1 to 5 under the breakfast scheme has reached approximately 19.34 lakh students. This was mentioned in the text stating "More recently, coverage of Classes 1 to 4 had reached about 19.34 lakh". Therefore, the coverage of Classes 1 through 5 under the breakfast scheme |
| 3 | second | correct | According to the information provided, coverage of Classes 1 to 5 under the breakfast scheme has reached approximately 19.34 lakh students. This was mentioned in the context given, stating "By then, the government said 17.53 lakh children across 34,987 schools were covered." However, it also noted that "More recently, coverage o |
| 4 | shown | correct | According to the information provided, the coverage of Classes 1 to 5 under the breakfast scheme had reached approximately 19.34 lakh students. This was mentioned in the context given, stating "By then, the government said 17.53 lakh children across 34,987 schools were covered." However, it also noted that "More recently, covera |
| 4 | second | correct | According to the information provided, coverage of Classes 1 to 5 under the breakfast scheme has reached approximately 19.34 lakh students. This was mentioned in the text stating "More recently, coverage of Classes 1 to Class 5 had reached about 19.34 lakh" students. |

### cricket_t20i:A26: With whom did Abhishek Sharma share the 108-run second-wicket alliance?

Gold answer: Ishan Kishan

**baseline** (631 words of context, entropy 1.90): 8 correct of 8 answers. Score 0.770 to 0.775, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. According to the text, Abhishek Sharma formed a partnership worth 108 runs with Ishan Kishan, indicating that these two players were the protagonists in this particular batting alliance. The passage mentions that Abhishek Sharma scored 69 runs in the se |
| 1 | second | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. The passage states that Abhishek Sharma was the protagonist in the 108-run second wicket alliance with Ishan Kishen, indicating that these were the players involved in the partnership. |
| 2 | shown | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. According to the text, Abhishek Sharma formed a partnership worth 108 runs with Ishan Kishan, indicating that these were the players involved in the specified run rate. No other player is mentioned alongside Abhishek in this particular alliance. Therefo |
| 2 | second | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. The passage states that "Abhishek was the protagonist in the 108-run secondwicket alliance (40 balls) with Ishan Kishan." This indicates that Abhishek Sharma formed the partnership with Ishan Kishan, while Sanju Samson departed early in the innings. The |
| 3 | shown | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. According to the text, Abhishek Sharma formed a partnership worth 108 runs with Ishan Kishan, indicating that these were the players involved in the second-wicket alliance mentioned in the passage. |
| 3 | second | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. This information can be found in the given text where it states "Abhishek was the protagonist in the 108-run secondwicket alliance (40 balls) with Ishan Kishan". The rest of the passage provides additional details about the match, including the scorecar |
| 4 | shown | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. According to the given text, Abhishek Sharma formed a partnership worth 108 runs with Ishan Kishan, indicating that these two batsmen were playing together throughout the innings. This information supports the statement that Abhishek Sharma partnered wi |
| 4 | second | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. The passage states that Abhishek was the protagonist in the 108-run second wicket alliance with Ishan Kishnan, indicating that these were the two batsmen involved in the partnership. |

**pruned** (167 words of context, entropy 1.06): 8 correct of 8 answers. Score 0.839 to 0.876, Not Confident on 1 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Ishan Kishan The given text does not provide information about who shared the 108-run second-wicket alliance with Abhishek Sharma. Therefore, we cannot determine from this passage whether Abhishek Sharma shared the alliance with anyone else. To accurately answer the question based solely on the provided context would require add |
| 1 | second | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. Based on the given context, Abhishek Sharma formed a partnership worth 108 runs with Ishan Kishan during their innings. This information is clearly stated in the text where it mentions "the 108-run second-wickets" that included both players. Therefore,  |
| 2 | shown | correct | Ishan Kishan The information given clearly states that Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. Therefore, the correct answer is: Abhishek Sharma shared the 1st wicket alliance with Ishan Kishen. |
| 2 | second | correct | Ishan Kishan The information given clearly states that Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. Therefore, the correct answer is: Ishan Kishan. |
| 3 | shown | correct | Ishan Kishan The passage states that "Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan". This clearly indicates that Abhishek Sharma shared the 108-run second wicket alliance with Ishan Kishan. Therefore, the correct answer is that Abhishek Sharma shared the second wicket alliance w |
| 3 | second | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. Based on the given context, it is clear that Abhishek Sharma formed this partnership with Ishan Kishan during the 108-run second wicket alliance mentioned in the text. This information is directly stated in the passage, making it unnecessary to provide  |
| 4 | shown | correct | Abhishek Sharma shared the 108-run second-wicket alliance with Ishan Kishan. According to the given text, Abhishek was part of a partnership with Ishan Kishan that lasted until the ninth over when both players were dismissed. The passage does not mention any other player sharing this particular wicket. Therefore, based solely on |
| 4 | second | correct | Ishan Kishan The information given states that Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan. Therefore, the correct answer is that Abhishek shared the 108-run second wicket alliance with Ishan Kishan. |

### breakfast_scheme:A54: Which micronutrient deficiencies has research associated with poor dietary diversity?

Gold answer: Iron, vitamin A and zinc

**baseline** (605 words of context, entropy 1.89): 4 correct of 4 answers. Score 0.775 to 0.775, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Poor dietary diversity has been linked to micronutrient deficiencies such as iron, vitamin A, and zinc. According to the given context, research has shown that poor dietary diversity can contribute to these deficiencies. |
| 1 | second | correct | Iron, vitamin A and zinc. Based on the information provided, research has associated poor dietary diversity with micronutrient deficiencies such as iron, vitamin A, and zinc. This conclusion is drawn from the statement that "Research has associated poor dietary diversity with micron nutrient deficiencies, including iron, vitamin |
| 2 | shown | correct | Poor dietary diversity has been linked to micronutrient deficiencies such as iron, vitamin A, and zinc. The research indicates that these deficiencies can arise due to inadequate intake of essential nutrients through varied diets. This association underscores the importance of ensuring diverse food consumption patterns to mainta |
| 2 | second | correct | Iron, vitamin A and zinc have been identified by research as micronutrient deficiencies associated with poor dietary diversity. Based on the information provided in the context, these specific nutrients - iron, vitamin A, and zinc - have been highlighted as being impacted due to inadequate dietary diversity. The passage mentions |

**pruned** (136 words of context, entropy 1.11): 4 correct of 4 answers. Score 0.866 to 0.875, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Iron, vitamin A, and zinc. The research indicates that poor dietary diversity is associated with micronutrient deficiencies such as these. |
| 1 | second | correct | Iron, vitamin A and zinc. The research indicates that poor dietary diversity is associated with micronutrient deficiencies such as iron, vitamin A and zinc. This conclusion is drawn from the statement that "Research has associated poor dietary diversity with micronutrient deficiencies, including iron, vitamin A and zinc." Theref |
| 2 | shown | correct | Iron, vitamin A, and zinc. The research indicates that poor dietary diversity is associated with these micronutrient deficiencies. The study mentioned in the context links poor dietary diversity to micronutrient deficiencies such as iron, vitamin A, and zinc, which are all discussed in relation to anaemia and other health issues |
| 2 | second | correct | Iron, vitamin A, and zinc. The research has shown that poor dietary diversity is associated with these micronutrient deficiencies. According to the given context, research has established this link between poor dietary diversity and iron, vitamin A, and zinc deficiencies. Therefore, the correct answer based on the information pr |

### breakfast_scheme:A50: Name one of the variety meals introduced in 2013.

Gold answer: Vegetable biryani; tomato, lemon or tamarind rice; masala eggs

**baseline** (645 words of context, entropy 3.37): 4 correct of 4 answers. Score 0.587 to 0.630, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | One of the variety meals introduced in 2013 was masala eggs. According to the given context, in 2013, the J Jayalalithaa government introduced variety meals, including vegetable biryani; tomato, lemon and tamarind rice; and masala eggs. This information aligns with the details provided in the passage regarding the introduction o |
| 1 | second | correct | One of the variety meals introduced in 2013 was vegetable biryani. Based on the information provided in the context, which states that "In 2013, the J Jayalalithaa government introduced variety meals, including vegetable biryani" - this sentence directly answers the question asked. No other specific meal types were mentioned bey |
| 2 | shown | correct | One of the variety meals introduced in 2013 was vegetable biryani. According to the passage, in 2013, the J Jayalalithaa government introduced variety meals, which included vegetable biryani. This meal was part of the expanded programme aimed at improving children's nutritional status and supporting their education. The introduc |
| 2 | second | correct | One of the variety meals introduced in 2013 was vegetable biryani. According to the given text, in 2013, the J Jayalalithaa government introduced variety meals, including vegetable biryani, which was part of the expanded program aimed at improving children's nutritional status and supporting their education and social advancemen |

**pruned** (180 words of context, entropy 2.60): 4 correct of 4 answers. Score 0.605 to 0.707, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | One of the variety meals introduced in 2013 was vegetable biryani. The passage states that "In 2013, the J Jayalalithaa government introduced variety meals, including vegetable biryani". This sentence directly answers the question by identifying vegetable biryani as one of the variety meals introduced in 1989. To provide more sp |
| 1 | second | correct | One of the variety meals introduced in 2013 was vegetable biryani. The passage states that "In 2013, the J Jayalalithaa government introduced variety meals, including vegetable biryani". This sentence clearly indicates that vegetable biryani is one of the meals introduced by the J Jayalalithaa administration in 2013. To provide  |
| 2 | shown | correct | One of the variety meals introduced in 2013 was vegetable biryani. The passage states that "In 2013, the J Jayalalithaa government introduced variety meals, including vegetable biryani". This sentence directly answers the question by identifying vegetable biryani as one of the variety meals introduced in 1989. However, since the |
| 2 | second | correct | Masala eggs. The passage mentions that in 2013, the J Jayalalithaa government introduced "variety meals" which include "masala eggs". Therefore, the correct answer is "Masala eggs." This response directly addresses the question by identifying one of the variety meals introduced in 2013 according to the information provided in th |

### breakfast_scheme:A23: On which anniversary of his government did Stalin announce the breakfast scheme?

Gold answer: The first anniversary

**baseline** (719 words of context, entropy 1.21): 2 correct, 1 false_abstain, 1 wrong of 4 answers. Score 0.848 to 0.851, Not Confident on 1 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the anniversary of Stalin's government when the breakfast scheme was announced, I'll follow these logical steps: 1. Identify the key information about the breakfast scheme. 2. Locate the specific date mentioned for the announcement. 3. Determine if there's any mention of an anniversary associated with the announceme |
| 1 | second | wrong | To determine the anniversary of Stalin's government when the breakfast scheme was announced, I'll follow these steps: 1. Identify the key information related to the announcement. 2. Determine the date associated with the announcement. 3. Calculate the number of years since the announcement based on the given data. Step 1: Key in |
| 2 | shown | false_abstain | To determine the anniversary of Stalin's government when the breakfast scheme was announced, I'll follow these steps: 1. Identify the key information about the breakfast scheme. 2. Locate the specific date mentioned regarding the announcement. 3. Determine if there's a connection between the announcement date and Stalin's govern |
| 2 | second | correct | To determine the anniversary of Stalin's government that announced the breakfast scheme, I'll analyze the given information: 1. The passage mentions that the scheme was "introduced" by Stalin. 2. It states that the scheme was "announced by Stalin on May 7, 2022." From these points, we can deduce that the breakfast scheme was int |

**pruned** (218 words of context, entropy 0.47): 4 correct of 4 answers. Score 0.903 to 0.945, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the correct answer, I'll analyze the given information step-by-step: 1. The context mentions that the scheme was announced by Stalin on May 7, 2022. 2. It states that this announcement occurred "on the first anniversary of his government". 3. Therefore, Stalin must have been the chief minister during the period betw |
| 1 | second | correct | To determine the correct answer, I will follow these steps: 1. Identify the key information needed - the announcement date of the breakfast scheme. 2. Scan through the given text for relevant dates related to the breakfast scheme. 3. Locate the specific mention of the announcement date. After carefully reviewing the text, I foun |
| 2 | shown | correct | To determine the correct answer, I will analyze the given information step-by-step: 1. The context mentions that the Chief Minister's Breakfast Scheme was announced by Stalin on May 7, 2022. 2. It states that this announcement was made "on the first anniversary of his government." Therefore, based on these facts, the correct ans |
| 2 | second | correct | To determine the correct answer, I'll analyze the information given: 1. The text mentions that the Chief Minister's Breakfast Scheme was announced by Stalin on May 7, 2022. 2. It states that this announcement occurred "on the first anniversary of his government." Therefore, based on these facts, the correct answer is: Stalin ann |

### breakfast_scheme:A06: About how many children joined the breakfast programme with the expansion to Classes 6 to 8?

Gold answer: About 15.30 lakh

**baseline** (660 words of context, entropy 1.40): 4 correct of 4 answers. Score 0.808 to 0.847, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Approximately 15. 30 lakh children joined the breakfast programme with the expansion to Classes 6 to 8. This information can be derived from the statement "With this, about 15. 30 lakhs children have joined the welfare programme that began four years ago with primary school students." which indicates that approximately 15. 30 mi |
| 1 | second | correct | Approximately 15.30 lakh children joined the breakfast programme with the expansion to Classes 6 to 8. This information can be extracted from the statement "With this, about 15.30 lakh students have joined the welfare programme that began four years ago with primary school students." which indicates that approximately 15.30 lakh |
| 2 | shown | correct | Approximately 15. 3 million children joined the breakfast programme with the expansion to Classes 6 to 8. This information can be derived from the statement "With this, about 15. 30 lakh children have joined the welfare programme that began four years ago with primary school students." which indicates that approximately 15. 3 mi |
| 2 | second | correct | Approximately 15.3 million students joined the breakfast programme with the expansion to Classes 6 to 8. According to the information provided, the Tamil Nadu government announced that approximately 15.30 lakh (or 15.3 million) children in Classes 6 to 8 across 44,984 government and government-aided schools would join the breakf |

**pruned** (194 words of context, entropy 0.71): 4 correct of 4 answers. Score 0.906 to 0.910, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Approximately 15.30 lakh children joined the breakfast programme after expanding it to cover students from Classes 6 to 8. This information is derived from the statement "With this, about 15.30 lakh (one hundred fifty-three thousand) children have joined the welfare programme that began four years ago with primary school student |
| 1 | second | correct | 15.30 lakh children joined the breakfast programme with the expansion to Classes 6 to 8. This information is derived from the statement "With this, about 15.30 lakh (one hundred fifty-three thousand) children have joined the welfare programme". The number refers to the increase in the number of children participating in the prog |
| 2 | shown | correct | Approximately 15.30 lakh children joined the breakfast programme after the expansion to Classes 6 to 8. This information is derived from the statement "With this, about 15.30 lakh (15.3 million) children have joined the welfare programme". The number includes both primary school students who were previously included and those ne |
| 2 | second | correct | Approximately 15.3 million children joined the breakfast programme after the expansion to Classes 6 to 8. This is based on the information provided in the context stating that "with this, about 15.30 lakh children have joined the welfare programme". To arrive at this figure, we convert 15.30 lakh (which means 15,30,000) into mil |

### sitharaman_investment:A04: What did Sitharaman describe as now being a "standing condition"?

Gold answer: Uncertainty

**baseline** (711 words of context, entropy 2.59): 4 correct of 4 answers. Score 0.589 to 0.590, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Uncertainty. Based on the given text, Finance Minister Nirmala Sitharaman described uncertainty as now being a "standing condition." This statement aligns with her call for the private sector to become the driver of investments, including in research and development (R&D), due to the current economic situation characterized by u |
| 1 | second | correct | Uncertainty. |
| 2 | shown | correct | Uncertainty. Based on the given text, Finance Minister Nirmala Sitharaman described uncertainty as now being a "standing condition." This statement aligns with her call for the private sector to be the driver of investments, including in research and development, due to the ongoing economic challenges and potential risks associa |
| 2 | second | correct | Uncertainty. |

**pruned** (183 words of context, entropy 1.91): 4 correct of 4 answers. Score 0.654 to 0.704, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Uncertainty. |
| 1 | second | correct | Uncertainty is now a "standing condition" according to Finance Minister Nirmala Sitharaman. This statement reflects her view that the current economic environment is characterized by ongoing challenges and unpredictability, which necessitates proactive measures such as preparing for future uncertainties through continuous resili |
| 2 | shown | correct | Uncertainty. Based on the given context, Finance Minister Nirmala Sitharaman described uncertainty as a "standing condition" for the coming years. This statement indicates that she believes the current state of economic unpredictability is likely to persist into the future, requiring proactive measures such as preparing for resi |
| 2 | second | correct | Uncertainty is now a standing condition. To elaborate further, she emphasized that the resilience currently exhibited by India's economy requires continuous preparation and investment, particularly in areas like research and development (R&D). This underscores her call for the private sector to take the lead in driving these inv |

### breakfast_scheme:A48: What was offered to children who did not eat eggs?

Gold answer: A 100-gram banana

**baseline** (618 words of context, entropy 2.24): 4 correct of 4 answers. Score 0.663 to 0.676, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Children aged 5 to 15 were provided one on every school working day, with a 100-gram banana offered to children who did not eat eggs. |
| 1 | second | correct | Children who did not eat eggs were offered a 100-gram banana. This information can be extracted from the given text which states "In 2013, the J Jayalalithaa government introduced variety meals, including vegetable biryani; tomato, lemon and tamarind rice; and masala eggs. In 1989, the M Karunanidhi government introduced one boi |
| 2 | shown | correct | Children aged 5 to 15 were provided one on every school working day, with a 100-gram banana offered to children who did not eat eggs. To answer the question "What was offered to children who did not eat bananas?", we need to look at the specific details given in the text: Children aged 5 to 15 who did not eat eggs were provided  |
| 2 | second | correct | Children who did not eat eggs were offered a 100-gram banana. According to the passage, if children aged 5 to 15 did not eat eggs, they would be given one boiled egg every school working day. Additionally, the article mentions that "In 2013, the J Jayalalithaa government introduced variety meals, including vegetable biryani; tom |

**pruned** (180 words of context, entropy 1.56): 4 correct of 4 answers. Score 0.769 to 0.804, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Children aged 5 to 15 were provided one boiled egg every school working day, with a 100-gram banana offered to children who did not eat eggs. The government aimed to provide nutritious meals to all children, but some might still prefer other foods like bananas. This policy ensured that no child went hungry despite their dietary  |
| 1 | second | correct | Children aged 5 to 15 were provided one boiled egg every school working day, with a 100-gram banana offered to children who did not eat eggs. The government aimed to provide nutritious meals to children, but some may still prefer other foods. However, it's important to note that this policy has been implemented since 1989 and co |
| 2 | shown | correct | Children aged 5 to 15 were provided one boiled egg every school working day, with a 100-gram banana offered to children who did not eat eggs. The government aimed to provide nutritionally balanced meals that catered to various dietary needs, ensuring that all children had access to essential nutrients regardless of their prefere |
| 2 | second | correct | Children aged 5 to 15 were provided one boiled egg every school working day, with a 100-gram banana offered to children who did not eat eggs. The context mentions that this policy was implemented by successive governments over time, starting with the M Karunanidhi government in 1989 and ending with the J Jayalalithaa government  |

### sitharaman_investment:A03: Which sector did Sitharaman call on to be the driver of investments?

Gold answer: The private sector

**baseline** (690 words of context, entropy 1.78): 4 correct of 4 answers. Score 0.782 to 0.796, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the given text, Finance Minister Nirmala Sitharaman called on the private sector to be the driver of investments, including in Research & Development (R&D). |
| 1 | second | correct | According to the given text, Finance Minister Nirmala Sitharaman called on the private sector to be the driver of investments, including in Research & Development (R&D). This aligns with the statement: "She added that the resilience being displayed by the Indian economy now has been built 'layer by layer' since 2014, with fiscal |
| 2 | shown | correct | According to the given text, Finance Minister Nirmala Sitharaman called on the private sector to be the driver of investments, including in Research & Development (R&D). This statement aligns with her remarks regarding the resilience needed for the coming years and the importance of continuous investment, particularly in areas l |
| 2 | second | correct | According to the given text, Finance Minister Nirmala Sitharaman called on the private sector to be the driver of investments, including in Research & Development (R&D). This aligns with her statement that with uncertainty now a "standing condition", the coming years demand preparation and that resilience needs to be continuousl |

**pruned** (183 words of context, entropy 1.12): 4 correct of 4 answers. Score 0.781 to 0.837, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Private sector must now lead investment cycle, including R&D. |
| 1 | second | correct | Private sector was called upon to be the driver of investments according to Finance Minister Nirmala Sitharaman. The passage states that she specifically mentioned the private sector should lead investments, including in Research & Development (R&D). |
| 2 | shown | correct | Private sector. Based on the information provided in the context, it is stated that Finance Minister Nirmala Sitharaman has called on the private sector to be the driver of investments, including in Research & Development (R&D). This aligns with the statement made in the given text where she emphasized that the private sector mu |
| 2 | second | correct | Private sector. According to the text, Finance Minister Nirmala Sitharaman specifically mentioned that the private sector should lead investments, including in Research & Development (R&D). This is evident from her statement that "the private sector must now lead investment cycle, including R&D." Additionally, she emphasized tha |

### chennai_metro:A43: Which Tamil Nadu Chief Ministers does the article say dealt with Prime Ministers from rival political formations?

Gold answer: M Karunanidhi, J Jayalalithaa, Palaniswami and M K Stalin

**baseline** (736 words of context, entropy 2.95): 4 correct of 4 answers. Score 0.634 to 0.670, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the text, the article mentions that leaders like M Karunanidhi, J Jayalalithaa, P Aliniswami, and M K Stalin dealt with Prime Ministers from rival political formations. These individuals were mentioned as having previously worked with Prime Ministers from different political backgrounds. The passage highlights how t |
| 1 | second | correct | According to the text, the article mentions that leaders like M Karunanidhi, J Jayalalithaa, P Alvariswami, and M K Stalin dealt with Prime Ministers from rival political formations. These individuals were mentioned in relation to their interactions with Prime Ministers during different periods, indicating that they were involve |
| 2 | shown | correct | According to the text, the Tamil Nadu Chief Ministers who dealt with Prime Ministers from rival political formations include M Karunanidhi, J Jayalalithaa, P Alpaniswami, and M K Stalin. These individuals were involved in interactions with Prime Ministers from different political camps during their tenure as Chief Ministers. The |
| 2 | second | correct | According to the article, the Tamil Nadu Chief Ministers who dealt with Prime Ministers from rival political formations were M Karunanidhi, J Jayalalithaa, P Alpaniswami, and M K Stalin. These individuals engaged with Prime Ministers from different political camps during their tenure as Chief Ministers. The passage highlights ho |

**pruned** (272 words of context, entropy 2.35): 4 correct of 4 answers. Score 0.694 to 0.740, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the text, the Chief Ministers who dealt with Prime Ministers from rival political formations include M.K. Stalin, M. Karunanidhi, J. Jayalalithaa, and V. Subramanian Swamy. However, since there seems to be a discrepancy between the options given (M. Karunanidhi, J Jayalalithaa, P. Chidambaram, and M. K Stalin) and t |
| 1 | second | correct | According to the text, M Karunanidhi, J Jayalalithaa, Palaniswami, and M K Stalin were mentioned as Chief Ministers who dealt with Prime Ministers from rival political formations. These individuals are referred to as having "dealt with Prime Ministers from rival political formations" in the passage. Therefore, the answer is: M K |
| 2 | shown | correct | According to the passage, the Chief Ministers who dealt with Prime Ministers from rival political formations include M Karunanidhi, J Jayalalithaa, Palaniswami, and M K Stalin. These individuals were mentioned as having handled meetings with Prime Ministers from opposing parties during their tenure as Chief Ministers. |
| 2 | second | correct | According to the passage, the Chief Ministers who are mentioned as having dealt with Prime Ministers from rival political formations include M. Karunanidhi, J. Jayalalithaa, P. Palaniswami, and M. K. Stalin. These individuals are noted for their dealings with Prime Ministers from different political parties. |

### breakfast_scheme:A02: On what date was the article about the expansion of the free breakfast scheme published?

Gold answer: September 22, 2026

**baseline** (666 words of context, entropy 1.16): 4 correct of 4 answers. Score 0.817 to 0.877, Not Confident on 1 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | September 22, 2026. To arrive at this answer, I carefully read through the given text and identified the specific date mentioned in relation to the article titled "Arun Janardhanan, published in The Indian Express on September 22, 2 |
| 1 | second | correct | September 22, 2026. To arrive at this answer, I carefully read through the given text and identified the specific date mentioned in relation to the article titled "Arun Janardhanan, published in The Indian Express on September 22, 2 |
| 2 | shown | correct | September 22, 2026. Based on the information provided in the context, the article "Arun Janardhanan, published in The Indian Express on September 22, 2 |
| 2 | second | correct | September 22, 2026. To determine the publication date of the article about the expansion of the free breakfast scheme, I looked at the information provided in the context. The relevant sentence states "An article by Arun Janardhanan, published in The Indian Express on September 22, 2 |

**pruned** (195 words of context, entropy 0.56): 4 correct of 4 answers. Score 0.832 to 0.899, Not Confident on 1 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The article was published on September 22, 2026. To arrive at this conclusion, I identified the specific date mentioned in the text that corresponds to when the article was written, which is "September 22, 20XX" where XX represents the current year (2026). This information clearly indicates the publication date of the article. |
| 1 | second | correct | The article "Vijay breaks bread with school kids as Tamil Nadu expands free breakfast scheme" was published on September 22, 2026. This information is derived from the given text which states that the article was published in The Indian Express on that specific date. To arrive at this conclusion, I examined the publication detai |
| 2 | shown | correct | September 22, 2026. The article was published on September 22, 2 |
| 2 | second | correct | The article was published on September 22, 2026. To arrive at this conclusion, I identified the specific date mentioned in the given text, which is "September 22, 20XX" where XX represents the year 2026. This information clearly indicates when the article was written, allowing me to determine that it was indeed published on Sept |

### sitharaman_investment:A27: According to Sitharaman, what sits at the centre of macroeconomic policy?

Gold answer: Strategic resource security

**baseline** (714 words of context, entropy 1.61): 8 correct of 8 answers. Score 0.799 to 0.829, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Strategic resource security sits at the centre of macroeconomic policy according to Sitharaman. This aligns with her statement that global openness remains important and that a more resilient global economy requires countries to diversify partnerships, keep markets open, honour commitments, and work together to keep trade stable |
| 1 | second | correct | Strategic resource security. Based on the given text, Sitharaman stated that strategic resource security "sits at the centre of macroeconomic policy." This indicates that according to her perspective, strategic resource security plays a crucial role in shaping macroeconomic policies. The context suggests that this priority align |
| 2 | shown | correct | Strategic resource security. According to the given text, Sitharaman stated that strategic resource security "sits at the centre of macroeconomic policy." This indicates that strategic resource security is considered crucial for managing the country's economic policies. |
| 2 | second | correct | Strategic resource security. Based on the given text, Sitharaman emphasized that strategic resource security "sits at the centre of macroeconomic policy." This indicates her belief that securing strategic resources is crucial for managing the country's economy effectively. |
| 3 | shown | correct | Strategic resource security. Based on the given text, Sitharaman emphasized that strategic resource security sits at the center of macroeconomic policy. This aligns with her statement that "strategic resource security 'sits at the centre of macroeconomic policy'" during her remarks at the Kautilya Economic Conclave organized by  |
| 3 | second | correct | Strategic resource security. Based on the given text, Sitharaman emphasized that strategic resource security "sits at the centre of macroeconomic policy." This statement reflects her focus on ensuring the country's strategic resources remain secure, which is crucial for maintaining macroeconomic stability and overall economic he |
| 4 | shown | correct | Strategic resource security sits at the centre of macroeconomic policy according to Sitharaman. This aligns with her statement that global openness remains important, adding that a more resilient global economy will need countries to diversify partnerships, keep markets open, honour commitments, and work together to keep trade s |
| 4 | second | correct | Strategic resource security sits at the centre of macroeconomic policy according to Sitharaman. This aligns with her statement that global openness remains important, adding that a more resilient global economy will need countries to diversify partnerships, keep markets open, honour commitments, and work together to keep trade s |

**pruned** (218 words of context, entropy 1.02): 8 correct of 8 answers. Score 0.830 to 0.867, Not Confident on 1 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Strategic resource security. The passage states that strategic resource security "sits at the centre of macroeconomic policy", indicating that this concept holds significant importance in managing economic affairs. |
| 1 | second | correct | Strategic resource security. The text states that strategic resource security "sits at the centre of macroeconomic policy", indicating that this concept holds significant importance in managing economic affairs. This conclusion is drawn from Sitharaman's statement about prioritizing structural autonomy in strategic inputs, empha |
| 2 | shown | correct | Strategic resource security. The text states that "strategic resource security 'sits at the centre of macroeconomic policy'." This indicates that Sitharaman believes strategic resource security is crucial for managing economic stability and growth. Therefore, the correct answer is: Strategic resource security sits at the centre  |
| 2 | second | correct | Strategic resource security. The text states that strategic resource security "sits at the centre of macroeconomic policy", indicating that this concept holds significant importance in shaping economic policies. |
| 3 | shown | correct | Strategic resource security. The text states that "strategic resource security 'sits at the centre of macroeconomic policy'." This aligns with Sitharaman's statement about the importance of strategic resource security in preparing for the coming years. The context mentions this as an area where India needs to focus due to global |
| 3 | second | correct | Strategic resource security. The passage states that "strategic resource security 'sits at the centre of macroeconomic policy'" referring to Sitharaman's statement about the importance of this topic. |
| 4 | shown | correct | Strategic resource security sits at the centre of macroeconomic policy according to Sitharaman. The text mentions this as part of her statement about preparing for the coming years, emphasizing the importance of strategic resource security in maintaining macroeconomic stability. |
| 4 | second | correct | Strategic resource security. The passage states that strategic resource security "sits at the centre of macroeconomic policy", indicating that this concept holds significant importance in shaping economic policies. This conclusion is drawn from the context where Sitharaman emphasized the critical role of strategic resource secur |

### breakfast_scheme:A36: In which four districts did all beneficiary schools studied record attendance gains?

Gold answer: Tirupathur, Perambalur, Ariyalur and Tiruvarur

**baseline** (642 words of context, entropy 2.69): 4 correct of 4 answers. Score 0.686 to 0.688, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the text, all beneficiary schools studied in Tirupathur, Perambalur, Ariyalur and Tiruvarur districts recorded gains in attendance. These districts are mentioned specifically in the passage as locations where the program showed improvement in student attendance. The text states that "All beneficiary schools studied  |
| 1 | second | correct | To determine the four districts where all beneficiary schools studied recorded attendance gains, we need to examine the information provided: 1. **All beneficiary schools studied in Tirupathur, Perambalur, Ariyalur and Tiruvarur districts recorded gains.** This statement indicates that all schools in these four districts showed  |
| 2 | shown | correct | According to the given text, all beneficiary schools studied in Tirupathur, Perambalur, Ariyalur and Tiruvarur districts recorded gains in attendance. These four districts are mentioned specifically in the passage as locations where the attendance increased significantly following the implementation of the breakfast program. The |
| 2 | second | correct | According to the given text, all beneficiary schools studied in Tirupathur, Perambalur, Ariyalur and Tiruvarur districts recorded gains in attendance. These four districts are mentioned specifically in the passage as locations where the attendance of schools covered by the breakfast programme increased significantly. The text st |

**pruned** (227 words of context, entropy 2.11): 4 correct of 4 answers. Score 0.723 to 0.761, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the four districts where all beneficiary schools studied recorded attendance gains, we need to identify the specific districts mentioned in the given text as having this outcome. According to the information provided: - The text mentions "Tirupathur" - It states "Perambalur" - It refers to "Ariyalur" - And it notes  |
| 1 | second | correct | Based on the information provided, all beneficiary schools studied in Tirupathur, Perambalur, Ariyalur, and Tiruvarur districts recorded gains in attendance. This conclusion is drawn from the statement "All beneficiary schools studied in Tirupathir, Perambalur, Ariyalarur and Tiruvurur districts recorded gains." The context ment |
| 2 | shown | correct | To determine the four districts where all beneficiary schools studied recorded attendance gains, I would need to identify the specific districts mentioned in the given text as having all schools showing improvement. However, based solely on the information provided: Tirupathur, Perambalur, Ariyalur, and Tiruvarur districts were  |
| 2 | second | correct | To determine the four districts where all beneficiary schools studied recorded attendance gains, I will follow these steps: 1. Identify the relevant information from the given text. 2. Extract the names of the districts mentioned as having attendance gains across all beneficiary schools. From the text, we can see that it states  |

### breakfast_scheme:A20: How many schools did the first phase of the Chief Minister's Breakfast Scheme cover?

Gold answer: 1,545

**baseline** (697 words of context, entropy 0.99): 4 correct of 4 answers. Score 0.859 to 0.869, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the given information, the first phase of the Chief Minister's Breakfast Scheme covered approximately 1,545 schools. This can be seen from the statement "the scheme's first phase covered about 1.14 lakh children in 1,545 schools". Therefore, the number of schools covered during the initial phase of the scheme was ar |
| 1 | second | correct | Approximately 1,545 schools. The information provided states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1.14 lakh children in 1,545 schools". This directly answers the question asked. To break down the numbers: - Number of children covered: 1.14 lakh (o |
| 2 | shown | correct | According to the given information, the first phase of the Chief Minister's Breakfast Scheme covered approximately 1,545 schools. This can be inferred from the statement "the scheme's first phase covered about 1.14 lakh children in 1,545 schools". |
| 2 | second | correct | According to the given text, the first phase of the Chief Minister's Breakfast Scheme covered about 1,545 schools. This information can be extracted from the sentence "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1.14 lakh children in 1,545 schools at a co |

**pruned** (212 words of context, entropy 0.47): 4 correct of 4 answers. Score 0.943 to 0.949, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The first phase of the Chief Minister's Breakfast Scheme covered approximately 1,545 schools. This information is derived from the given context stating "the scheme's first phase covered about 1.14 lakh children in 1,545 schools". |
| 1 | second | correct | The first phase of the Chief Minister's Breakfast Scheme covered about 1,545 schools. This information is derived from the given context stating "the scheme's first phase covered about 1.14 lakh children in 1,545 schools". |
| 2 | shown | correct | The first phase of the Chief Minister's Breakfast Scheme covered about 1,545 schools. This information is derived from the given text stating "the scheme's first phase covered about 1.14 lakh children in 1,545 schools". |
| 2 | second | correct | According to the given information, the first phase of the Chief Minister's Breakfast Scheme covered approximately 1,545 schools. This figure is mentioned in the context where it states "the scheme's first phase covered about 1.14 lakh children in 1,545 schools". Therefore, the number of schools covered during the initial phase  |

### breakfast_scheme:A44: For how many days a year were midday meals provided under the 1956 scheme?

Gold answer: 200 days

**baseline** (682 words of context, entropy 1.14): 4 correct of 4 answers. Score 0.846 to 0.864, Not Confident on 1 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | 200 days a year. According to the given context, in 1956, Congress Chief Minister K Kamaraj expanded the idea across Tamil Nadu, providing midday meals to children from poor families for 200 days a year, which was later expanded upon in subsequent years. The program grew substantially since 2022, with the latest expansion coveri |
| 1 | second | correct | 200 days a year. Based on the information provided in the context, the midday meals under the 1956 scheme were provided for 200 days a year. This can be inferred from the statement "Congress Chief Minister K Kamaraj expanded the idea across Tamil Nadu, providing midday meals to children from poor families for 200 days a week." T |
| 2 | shown | correct | 200 days a year. Based on the information provided in the context, the 1956 scheme provided midday meals to children from poor families for 200 days a year. This can be inferred from the statement "Congress Chief Minister K Kamaraj expanded the idea across Tamil Nadu, providing midday meals to children from poor familes for 200  |
| 2 | second | correct | 200 days a year. Based on the information provided in the context, the 1956 scheme provided midday meals to children from poor families for 200 days a year. This can be inferred from the statement "Congress Chief Minister K Kamaraj expanded the idea across Tamil Nadu, providing midday meals to children from poor familes for 200  |

**pruned** (195 words of context, entropy 0.64): 4 correct of 4 answers. Score 0.894 to 0.918, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | 200 days a year. The information given states that "Congress Chief Minister K Kamaraj expanded the idea across Tamil Nadu, providing midday meals to children from poor families for 200 days a year." This directly answers the question about the duration of the midday meals program during the 1956 scheme. |
| 1 | second | correct | Under the 1956 scheme, midday meals were provided for 200 days a year. This information is derived from the context which states that "Congress Chief Minister K Kamaraj expanded the idea across Tamil Nadu, providing midday meals to children from poor families for 200 days a week." |
| 2 | shown | correct | Under the 1956 scheme, midday meals were provided for 200 days a year. This was an expansion of the original idea that had been implemented in Tamil Nadu since then. The program aimed to provide food to children from poor families during their lunch break, which was crucial for their nutritional needs. The context mentions this  |
| 2 | second | correct | Under the 1956 scheme, midday meals were provided for 200 days a year. This was an expansion of the original idea that had been implemented across Tamil Nadu starting from 1956. The context clearly states that "Congress Chief Minister K Kamaraj expanded the idea across Tamil Nadu, providing midday meals to children from poor fam |

### chennai_metro:A38: At about what time did Modi offer prayers at the temple?

Gold answer: About 1.40 pm

**baseline** (730 words of context, entropy 1.24): 8 correct of 8 answers. Score 0.824 to 0.859, Not Confident on 3 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | About 1. 40 pm. Based on the information provided in the context, Modi offered prayers at the Jalakandeshwarar Temple at about 1. 40 pm during his visit to IIT Madras. This timing aligns with the details given in the passage regarding Vijay's accompaniment to the temple visit. |
| 1 | second | correct | About 1.40 pm. Based on the information provided in the context, Modi offered prayers at the Jalakandeshwarar Temple at approximately 1.40 pm. This timing is mentioned in the passage where it states, "There, at about 1.40 pm, Modi offered prayers at the Jalakkandeswarar Temple." The exact time given is crucial for understanding  |
| 2 | shown | correct | About 1. 40 pm. The information given states that Modi offered prayers at the Jalakandeshwarar Temple at about 1. 40 pm. This corresponds directly to the time mentioned in the context where it says "There, at about 1. 4 0 pm, Modi offered prayers at the Jalakendeshwarar Temple." Therefore, the answer to the question "At about wh |
| 2 | second | correct | About 1. 40 pm. Based on the information provided in the context, Modi offered prayers at the Jalakandeshwarar Temple at approximately 1. 40 pm during his visit to IIT Madras. This timing aligns with the details given in the passage regarding the schedule of events during Modi's trip to Tamil Nadu. |
| 3 | shown | correct | About 1. 40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1:40 PM. This timing aligns with the passage mentioning that Vijay and Arlekar accompanied Modi for the temple visit, which occurred after Vijay and Modi arrived at the campus. Therefore |
| 3 | second | correct | About 1. 40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1:40 PM. This timing is mentioned in the passage where it states, "There, at about 1. 40 pm, Modi offered prayers at the Jalakendeshwarar Temple." |
| 4 | shown | correct | Around 1.40 pm. Based on the information provided in the context, it states that Modi offered prayers at the Jalakandeshwarar Temple at about 1.40 pm. This corresponds to the relevant part of the text which mentions "There, at about 1.40pm, Modi offered prayers at the Jalakendeshwarar Temple." Therefore, the exact time Modi offe |
| 4 | second | correct | About 1. 40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1:40 PM. This timing aligns with the statement in the text where it mentions "There, at about 1. 40 pm, Modi offered prayers at the Jalakendeshwarar Temple." Therefore, the exact time Mo |

**pruned** (184 words of context, entropy 0.76): 8 correct of 8 answers. Score 0.902 to 0.917, Not Confident on 0 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Around 1.40 pm. The information provided indicates that Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1.40 pm. This timing is mentioned specifically when discussing Vijay's accompanying Modi to the temple during their visit to IIT Madras. Therefore, the correct answer based on the given context is |
| 1 | second | correct | Around 1.40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1.40 pm when Vijay and Arlekar accompanied him to the campus. This timing is mentioned as part of the detailed account of Modi's journey and interactions during this event. |
| 2 | shown | correct | Around 1.40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1.40 pm when he arrived at the campus of IIT Madras. This timing is mentioned as part of the details surrounding Modi's visit to the temple during his journey through Tamil Nadu. |
| 2 | second | correct | Around 1.40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1.40 pm when Vijay and Arlekar accompanied him to the campus. This timing is mentioned as part of the detailed account of Modi's journey and interactions during his visit to IIT Madras. |
| 3 | shown | correct | About 1.40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1.40 pm when Vijay accompanied him to the campus. This timing is mentioned specifically as part of the details given about Modi's visit to the temple during his journey to IIT Madras. |
| 3 | second | correct | Around 1.40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1.40 pm. This timing is mentioned specifically when describing Modi's temple visit during his journey towards IIT Madras. The passage states that "there, at about 1.40 pm, Modi offered p |
| 4 | shown | correct | About 1.40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1.40 pm when Vijay accompanied him to the campus. This timing is mentioned as part of the detailed description of Modi's journey and interactions during his visit to IIT Madras. |
| 4 | second | correct | Around 1.40 pm. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar Temple at approximately 1.40 pm when Vijay and Arlekar accompanied him to the campus. This timing is mentioned as part of the detailed account of Modi's journey and interactions during his visit to IIT Madras. |

### chennai_metro:A31: What was the total worth of the package of projects that the Metro inauguration was part of?

Gold answer: More than Rs 13,000 crore

**baseline** (667 words of context, entropy 1.82): 4 correct of 4 answers. Score 0.794 to 0.795, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The Metro inauguration was part of a larger package of projects worth more than Rs 13,000 crore, including national highway works worth Rs 3,700 crore, the Karaikal-Peralam railway line, five redeveloped railway stations, port infrastructure projects and the Sudha Gopalakrishnan Brain Centre at IIT Madras. To arrive at this answ |
| 1 | second | correct | The Metro inauguration was part of a larger package of projects worth more than Rs 13,000 crore, including national highway works worth Rs 3,700 crore, the Karaikal-Peralam railway line, five redeveloped railway stations, port infrastructure projects and the Sudha Gopalakrishnan Brain Centre at IIT Madras. To arrive at this answ |
| 2 | shown | correct | The Metro inauguration was part of a larger package of projects worth more than Rs 13,000 crore, including national highway works worth Rs 3,700 crore, the Karaikal-Peralam railway line, five redeveloped railway stations, port infrastructure projects and the Sudha Gopalakrishnan Brain Centre at IIT Madras. To arrive at this answ |
| 2 | second | correct | The Metro inauguration was part of a larger package of projects worth more than Rs 13,000 crore, including national highway works worth Rs 3,700 crore, the Karaikal-Peralam railway line, five redeveloped railway stations, port infrastructure projects and the Sudha Gopalakrishnan Brain Centre at IIT Madras. To determine the total |

**pruned** (173 words of context, entropy 1.35): 4 correct of 4 answers. Score 0.837 to 0.848, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The total worth of the package of projects that the Metro inauguration was part of is more than Rs 13,000 crore. This includes the Rs 4,900-crore Metro project, as well as national highway works worth Rs 3,700 crore, the Karaikal-Peralam railway line, five redeveloped railway stations, port infrastructure projects, and the Sudha |
| 1 | second | correct | The total worth of the package of projects that the Metro inauguration was part of is more than Rs 13,000 crore. This includes the Rs 4,900-crore Metro project, as well as national highway works worth Rs 3,700 crore, the Karaikal-Peralam railway line, five redeveloped railway stations, port infrastructure projects, and the Sudha |
| 2 | shown | correct | The total worth of the package of projects that the Metro inauguration was part of is more than Rs 13,000 crore. This includes the Rs 4,900-crore Metro project covering a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, as well as other projects such as national highway works worth Rs 3,700 crore, the Karaika |
| 2 | second | correct | The total worth of the package of projects that the Metro inauguration was part of is more than Rs 13,000 crore. This includes the Rs 4,900-crore Metro project, as well as national highway works worth Rs 3,700 crore, the Karaikal-Peralam railway line, five redeveloped railway stations, port infrastructure projects, and the Sudha |

### cricket_t20i:A18: What were Naman Dhir's bowling figures in the third T20I?

Gold answer: Two for 39

**baseline** (627 words of context, entropy 1.65): 4 correct of 4 answers. Score 0.754 to 0.761, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Naman Dhir's bowling figures in the third T20I were 2/39. Based on the information provided, it states "Naman Dhir (two for 39) did the job with his secondary skill". This indicates that Dhir's bowling figures were 2 for 39. |
| 1 | second | correct | Naman Dhir took 2/39 in the third T20I match against West Indies. He removed both Shimron Hetmyer and Kamil Pooran with his secondary skills, including hitting them with a ball that deflected off their pads and then knocking them down with a single hit. This performance helped India secure a win despite the loss of key players l |
| 2 | shown | correct | Naman Dhir scored 2/39 in the third T20I match against the West Indies. He removed both Shimron Hetmyer and Kamil Pooran with his secondary skills, including hitting the ball off the pads and scoring three sixes off Kamil. This performance contributed significantly to India's victory, helping them secure a 2-1 lead in the series |
| 2 | second | correct | Naman Dhir's bowling figures in the third T20I were 2/39. Based on the given text, it states "Naman Dhir (two for 39) did the job with his secondary skill". This indicates that Dhir's bowling figures were 2/39. To provide a complete answer, I will include the total run rate mentioned in the context, which is 2.25. Therefore, the |

**pruned** (194 words of context, entropy 1.20): 4 correct of 4 answers. Score 0.834 to 0.839, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Naman Dhir took 2 wickets for 39 runs. Based on the information provided in the context, it is stated that Naman Dhir removed two batsmen, Shimron Hetmyer and Kamil Pooran, during the match. His contribution was significant enough to be noted as "secondary skill" in the context, indicating he played a crucial role in the team's  |
| 1 | second | correct | Naman Dhir took 2 wickets for 39 runs with the help of his spin bowling skills. He dismissed both Shimron Hetmyer and Kamil Pooran during this match. His performance was crucial in limiting India's scoring rate and helping West Indies secure a win. |
| 2 | shown | correct | Naman Dhir took 2 wickets for 39 runs in the third T20I. To arrive at this answer, I analyzed the given text which states "Naman Dhir (two for 39) did the job" indicating he took 2 wickets and conceded 39 runs. Therefore, combining these details gives us the total number of wickets taken and the run rate per wicket. This informa |
| 2 | second | correct | Naman Dhir took 2 wickets for 39 runs. Based on the information provided in the context, it is stated that "Naman Dhir (two for 39)" did the job with his secondary skill by removing set batters Shimron Hetmyer and Kamil Pooran. This indicates that Dhir took two wickets for 39 runs during the match. Therefore, the correct answer  |

### breakfast_scheme:A21: What was the cost of the first phase of the Chief Minister's Breakfast Scheme?

Gold answer: Rs 33.56 crore

**baseline** (697 words of context, entropy 1.39): 4 correct of 4 answers. Score 0.838 to 0.842, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information can be extracted directly from the given context, which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at |
| 1 | second | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information can be extracted from the given text which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a cost of Rs |
| 2 | shown | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. To arrive at this answer, I identified the relevant information from the given context, which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children |
| 2 | second | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information can be extracted directly from the given context, which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at |

**pruned** (208 words of context, entropy 0.94): 4 correct of 4 answers. Score 0.877 to 0.887, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information is derived from the given context stating "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a cost of Rs 33. 5 6 |
| 1 | second | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information is derived from the given context stating "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a cost of Rs 33. 5 6 |
| 2 | shown | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. This information is derived from the given text stating "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1. 14 lakh children in 1, 545 schools at a cost of Rs 33. 5 6 cr |
| 2 | second | correct | The cost of the first phase of the Chief Minister's Breakfast Scheme was Rs 33. 56 crore. According to the given context, this program was announced on May 7, 2022, by then DMK government leader M K Stalin, covering approximately 1. 14 lakh children in 1, 545 schools. This initial phase had a budget of Rs 33. 5 million. |

### chennai_metro:A19: Towards which locality did Modi's convoy travel from the airport?

Gold answer: Porur

**baseline** (679 words of context, entropy 1.60): 4 correct of 4 answers. Score 0.802 to 0.805, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Modi's convoy traveled towards Porur after leaving the airport. According to the text, Modi's convoy started its journey from the airport and headed towards Porur, indicating that Porur is likely the destination of the convoy. The passage mentions that Modi's convoy travelled towards Porur before proceeding further. Therefore, t |
| 1 | second | correct | Modi's convoy traveled towards Porur after landing at Chennai Airport. The passage states that Modi's convoy "travelled towards Porur" shortly after arriving at the airport. This indicates that Modi's convoy departed from the airport towards the location known as Porur. Therefore, the correct answer is: Modi's convoy traveled to |
| 2 | shown | correct | Modi's convoy traveled towards Porur after landing in Chennai around 11.10 am. The passage mentions that Modi's convoy travelled towards Porur after Vijay's convoy followed him at the airport. Therefore, Modi's convoy started its journey from the airport towards Porur. |
| 2 | second | correct | Modi's convoy traveled towards Porur from the airport. This information is derived from the given text stating that "As Modi's convoy travelled towards Porur, BJP workers lined sections of the route and the Prime Minister waved from his vehicle." Additionally, the passage mentions that Modi and Vijay arrived at Porur Bypass stat |

**pruned** (195 words of context, entropy 1.15): 4 correct of 4 answers. Score 0.826 to 0.834, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the destination of Modi's convoy after leaving the airport, we need to follow these steps: 1. Identify the starting point: Modi landed in Chennai around 11:10 AM. 2. Determine the next location mentioned: Vijay received Modi at the airport with a shawl, bouquet, and handshake. 3. Follow the journey details: Modi's c |
| 1 | second | correct | To determine the destination of Modi's convoy after leaving the airport, we need to identify the location mentioned next in the given text. According to the passage, "From Porur, the Prime Minister proceeded by road towards IIT Madras". Therefore, Modi's convoy traveled towards IIT Madras from the airport. This information is de |
| 2 | shown | correct | To determine the destination of Modi's convoy after leaving the airport, we need to follow the sequence of events described in the text: 1. Modi arrived at the airport. 2. He was met by Vijay and other officials. 3. They traveled towards Porur. 4. At Porur, Modi continued to IIT Madras. 5. Upon reaching IIT Madras, he visited th |
| 2 | second | correct | To determine the destination of Modi's convoy after leaving the airport, we need to follow these steps: 1. Identify the starting point of the convoy. 2. Determine the direction of travel based on the information given. From the context, we know that Modi landed in Chennai around 11:10 AM. He then traveled towards Porur. Therefor |

### chennai_metro:A56: Which river-linking project did Vijay seek approval for?

Gold answer: The Godavari-Cauvery river-linking project

**baseline** (717 words of context, entropy 2.08): 4 correct of 4 answers. Score 0.722 to 0.726, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the given text, Vijay sought approval for the Godavari-Cauvery river linking project. This can be inferred from the passage where it states that "Vijay presented a substantial list of demands: approval for Chennai Metro Phase III, reconsideration of Metro proposals for Coimbatore and Madurai, support for an intersta |
| 1 | second | correct | According to the given text, Vijay sought approval for the Godavari-Cauvery river-linking project. This can be inferred from the passage which states that during the meeting, Vijay presented a substantial list of demands including "approval for the Godavari-Cauvary river-linking project". Therefore, the answer to the question "W |
| 2 | shown | correct | According to the given text, Vijay sought approval for the Godavari-Cauvery river-linking project. This can be inferred from the passage which states that during the meeting, Vijay presented a substantial list of demands including "approval for the Godavari-Cauvary river-linking project". Therefore, the answer to the question is |
| 2 | second | correct | According to the given text, Vijay sought approval for the Godavari-Cauvery river-linking project. This can be inferred from the passage where it states, "Vijay also presented a substantial list of demands: approval for Chennai Metro Phase III, reconsideration of Metro proposals for Coimbatore and Madurai, support for an interst |

**pruned** (205 words of context, entropy 1.64): 4 correct of 4 answers. Score 0.789 to 0.794, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the given information, Vijay sought approval for the Godavari-Cauvery river-linking project during his meeting with Narendra Modi. This was part of the larger list of demands he presented to the Prime Minister, which included other significant requests such as the approval for Chennai Metro Phase III, reconsideratio |
| 1 | second | correct | The Godavari-Cauvery river-linking project. According to the passage, during his meeting with Narendra Modi, Vijay presented a demand for the approval of the Godavari-Cauvery river linking project. This is evident from the statement "Vijay also presented a substantial list of demands: approval for Chennai Metro Phase III, recons |
| 2 | shown | correct | The Cauvery-Godavari river linking project. The passage states that "Vijay presented a substantial list of demands" which included "approval for the Godavari-Cauvery river-linking project". Therefore, the river-linking project Vijay sought approval for was the Godavari-Cauvery River Linking Project. This can be inferred from the |
| 2 | second | correct | According to the given information, Vijay sought approval for the Godavari-Cauvery river-linking project during his visit to Narendra Modi. This was part of a larger list of demands he presented to the Prime Minister, which included other infrastructure-related requests such as the approval for Chennai Metro Phase III and the Ca |

### chennai_metro:A11: Which national party is Vijay's government in alliance with?

Gold answer: The Congress

**baseline** (706 words of context, entropy 2.52): 4 correct of 4 answers. Score 0.722 to 0.728, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the passage, Vijay's government is in alliance with the Congress (R). Specifically, the text states: "For a Chief Minister heading a government in alliance with the Congress, it was an unusual sequence, made more conspicuous by the turmoil in Delhi following Gandhi's detention and Vijay's decision not to publicly co |
| 1 | second | correct | According to the text, Vijay's government is in alliance with the Congress (R). Specifically, the passage states: "For a Chief Minister heading a government in alliance with the Congress, it was an unusual sequence..." This indicates that Vijay's government is aligned with the ruling party in India, which is the Indian National  |
| 2 | shown | correct | According to the passage, Vijay's government is in alliance with the Congress (R). Specifically, the text states that "For a Chief Minister heading a government in alliance with the Congress, it was an unusual sequence". This indicates that Vijay's government is aligned with the ruling party in New Delhi - the Indian National Co |
| 2 | second | correct | According to the text, Vijay's government is in alliance with the Congress (R). Specifically, the passage states: "For a Chief Minister heading a government in alliance with the Congress, it was an unusual sequence, made more conspicuous by the turmoil in Delhi following Gandhi's detention and Vijay's decision not to publicly co |

**pruned** (253 words of context, entropy 2.08): 4 correct of 4 answers. Score 0.748 to 0.765, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the text, Vijay's government is in alliance with the Congress Party. This can be inferred from the statement "For a Chief Minister heading a government in alliance with the Congress, it was an unusual sequence". The Congress Party is referred to as the "Leader of the Opposition" in the Lok Sabha, indicating its role |
| 1 | second | correct | According to the given text, Vijay's government is in alliance with the Congress Party. This can be inferred from the statement that "For a Chief Minister heading a government in alliance with the Congress, it was an unusual sequence". The Congress Party is described as being in opposition against the ruling Bharatiya Janata Par |
| 2 | shown | correct | According to the given text, Vijay's government is in alliance with the Congress party. The passage mentions that Vijay is "heading a government in alliance with the Congress". Therefore, the correct answer is: Vijay's government is in alliance with Congress. |
| 2 | second | correct | According to the text, Vijay's government is in alliance with the Congress party. This can be inferred from the sentence stating that "For a Chief Minister heading a government in alliance with the Congress, it was an unusual sequence". The Congress party is mentioned as being allied with Vijay's government, which aligns with th |

### cricket_t20i:A23: What nickname does the report give Abhishek Sharma in the shortest format?

Gold answer: "Dada of off-side"

**baseline** (634 words of context, entropy 1.74): 4 correct of 4 answers. Score 0.790 to 0.798, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Dada of off-side The report gives Abhishek Sharma the nickname "Dada of off-side" in the shortest format. This refers to his ability to clear boundaries easily while playing as an off-the-side batsman. The text highlights how this nickname reflects his skill and effectiveness in hitting the ball cleanly through the fielding posi |
| 1 | second | correct | The report gives Abhishek Sharma the nickname "Dada of off-side". This nickname refers to his street-smart approach in the PowerPlay and his ability to clear boundaries easily while batting. The nickname highlights his effectiveness in scoring runs and his role as a key player in the Indian team. The name "Dada" means father in  |
| 2 | shown | correct | The report gives Abhishek Sharma the nickname "Dada of off-side". This nickname highlights his ability to clear boundaries easily while playing as a middle-order batsman, often finding space between sweep covers and long-on positions. The term suggests he has a knack for scoring runs efficiently, especially near the offside regi |
| 2 | second | correct | Dada of off-side The report gives Abhishek Sharma the nickname "Dada of off-side" in the shortest format. This refers to his ability to clear boundaries easily while batting, often hitting them cleanly and scoring runs efficiently. He is described as showing "why he is the 'Dada of off-side' in the shortest format," indicating h |

**pruned** (165 words of context, entropy 1.30): 4 correct of 4 answers. Score 0.837 to 0.837, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Dada of off-side In the shortest format, the report gives Abhishek Sharma the nickname "Dada of off-side". This nickname highlights his skillful batting ability and strategic thinking in the field, particularly when it comes to clearing boundaries near the offside region. The term "Dada" often carries connotations of wisdom and  |
| 1 | second | correct | Dada of off-side The report refers to Abhishek Sharma as the "Dada of off-side" in the shortest format of cricket, highlighting his skillful batting ability that allows him to clear boundaries easily when positioned near the covers. This nickname underscores his effectiveness in the game's fast-paced nature where quick shots can |
| 2 | shown | correct | Dada of off-side The report refers to Abhishek Sharma as the "Dada of off-side" in the shortest format of cricket, highlighting his skillful batting ability that allows him to clear boundaries easily while playing defensively. This nickname underscores his expertise in hitting the ball out of the ground efficiently, which is cru |
| 2 | second | correct | Dada of off-side The report refers to Abhishek Sharma as the "Dada of off-side" in the shortest format of cricket, highlighting his skillful batting ability that allows him to clear boundaries easily when positioned near the off-stump area. This nickname underscores his reputation as an exceptional player known for his ability t |

### breakfast_scheme:A46: Which age group of malnourished children did the 1982 programme initially target?

Gold answer: Children aged 2 to 9

**baseline** (618 words of context, entropy 1.82): 4 correct of 4 answers. Score 0.766 to 0.798, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The 1982 programme initially targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This information can be extracted directly from the given text which states "the Nutritious Meal Programme, initially targeting malnourished children aged 1 to 9 in rural preschools" but specifies that it later widene |
| 1 | second | correct | The 1982 Nutritious Meal Programme initially targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This information can be extracted from the given text which states "the Nutritious Meal Programme, initially targeting malnourished children aged 1 to 9 in rural preschools". |
| 2 | shown | correct | According to the given context, the 1982 Nutritious Meal Programme initially targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This program aimed to address malnutrition through midday meals, which were provided for 200 days a year. The focus was on improving the nutritional status of these youn |
| 2 | second | correct | The 1982 Nutritious Meal Programme initially targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This information can be extracted directly from the given text which states "the programme initially targeting malnourished children aged 1 to 9 in rural preschools". However, there seems to be an erro |

**pruned** (207 words of context, entropy 1.41): 4 correct of 4 answers. Score 0.820 to 0.846, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The 1982 programme initially targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This information is derived from the statement "CM M G Ramachandran substantially expanded the programme in 1982 as the Nutritious Meal Programme, initially targeting malnourished children aged 1 to 9 in rural prescho |
| 1 | second | correct | The 1982 programme initially targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This information is derived from the given text which states "in 1982 as the Nutritious Meal Programme, initially targeting malnourished children aged 1 to 9 in rural preschools". However, there seems to be an error i |
| 2 | shown | correct | The 1982 programme initially targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This information is derived from the given text which states "in 1982 as the Nutritious Meal Programme, initially targeting malnourished children aged 1 to 9 in rural preschools". However, it should be noted that ther |
| 2 | second | correct | The 1982 programme initially targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This information is derived from the given text which states "in 1982 as the Nutritious Meal Programme, initially targeting malnourished children aged 1 to 9 in rural preschools". However, it should be noted that the  |

### chennai_metro:A52: For which phase of Chennai Metro did Vijay seek approval from the Prime Minister?

Gold answer: Phase III

**baseline** (692 words of context, entropy 1.95): 4 correct of 4 answers. Score 0.786 to 0.793, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine which phase of Chennai Metro Vijay sought approval from the Prime Minister, we need to analyze the information given in the text. According to the passage, Vijay presented a list of demands during the meeting with Prime Minister Modi, which included approval for Chennai Metro Phase III. Therefore, the answer is: Vij |
| 1 | second | correct | To determine which phase of Chennai Metro Vijay sought approval from the Prime Minister, we need to analyze the information given in the text: 1. The passage mentions that Vijay presented a list of demands during the meeting. 2. One of the demands listed was the approval for Chennai Metro Phase III. 3. This is the specific phase |
| 2 | shown | correct | To determine which phase of Chennai Metro Vijay sought approval from the Prime Minister, we need to analyze the information given in the text. According to the passage, Vijay presented a list of demands during the meeting with Prime Minister Modi, including approval for Chennai Metro Phase III. Therefore, the answer is: Vijay so |
| 2 | second | correct | To determine which phase of Chennai Metro Vijay sought approval from the Prime Minister, we need to analyze the information provided in the text. According to the passage, Vijay presented a list of demands during the meeting with Prime Minister Modi, including approval for Chennai Metro Phase III. Therefore, the answer is: Vijay |

**pruned** (194 words of context, entropy 1.54): 4 correct of 4 answers. Score 0.822 to 0.828, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine which phase of Chennai Metro Vijay sought approval from the Prime Minister, we need to look at the information provided about his presentation of demands during their meeting. According to the given text, Vijay presented a list of demands that included "approval for Chennai Metro Phase III." Therefore, Vijay sought  |
| 1 | second | correct | To determine the specific phase of Chennai Metro that Vijay sought approval for, we need to look at the details provided in the text. According to the passage, during their meeting, Vijay presented a list of demands to the Prime Minister, including approval for Chennai Metro Phase III. Therefore, Vijay sought approval for Chenna |
| 2 | shown | correct | To determine which phase of Chennai Metro Vijay sought approval from the Prime Minister, we need to examine the information provided about his presentation of demands during their meeting. According to the given text, Vijay presented a list of demands that included "approval for Chennai Metro Phase III". Therefore, Vijay sought  |
| 2 | second | correct | To determine the specific phase of Chennai Metro that Vijay sought approval from the Prime Minister, we need to identify the phase mentioned in the given text where he presented his demands. According to the information provided, Vijay presented a list of demands during their meeting, which included approval for Chennai Metro Ph |

### chennai_metro:A36: At which station does the new Metro stretch connect with the existing network?

Gold answer: Vadapalani

**baseline** (632 words of context, entropy 1.84): 8 correct of 8 answers. Score 0.748 to 0.802, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani. To arrive at this answer, I analyzed the given text which states "The new Metro stretch connects Chennai's western outskirts with the existing network at Vadapallini". This sentence clearly indicates that the new Metro stretch conne |
| 1 | second | correct | The new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani. According to the given context, the new Metro stretch connects Chennai's western suburban areas with the existing network at Vadapallli. This information is derived from the statement "The new Metro stretch connects Chennai's wester |
| 2 | shown | correct | The new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani. According to the given context, the new Metro stretch connects Chennai's western suburban areas with the existing network at Vadapallini. This information is derived from the statement "The new Metro stretch connects Chennai's weste |
| 2 | second | correct | The new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani. According to the given context, the new Metro stretch connects Chennai's western suburban areas with the existing network at Vadapallli. This information is derived from the statement "The new Metro stretch connects Chennai's wester |
| 3 | shown | correct | The new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani. To arrive at this answer, I analyzed the given text, focusing on the information about the new Metro stretch's location and its relationship with the existing network. Specifically, the passage states "The new Metro stretch connects |
| 3 | second | correct | The new Metro stretch connects with the existing network at Vadapalani. To arrive at this answer, I analyzed the given text, focusing on the information provided about the new Metro stretch's starting point (Poonamallee Bypass) and its destination (Vadapalani). This allowed me to deduce that the new Metro stretch connects with t |
| 4 | shown | correct | The new Metro stretch connects with the existing network at Vadapalani. According to the given context, "the new Metro stretch connects Chennai's western suburbs with the existing network at Vadapallini." This information is clearly stated in the passage, answering the question directly without any ambiguity. To provide a concis |
| 4 | second | correct | The new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani. To arrive at this answer, I analyzed the given text which states "The new Metro stretch connects Chennai's western outskirts with the existing network at Vadapallini". This sentence clearly indicates that the new metro line connects |

**pruned** (173 words of context, entropy 1.43): 8 correct of 8 answers. Score 0.831 to 0.837, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The new Metro stretch connects with the existing network at Vadapalani. To arrive at this answer, I analyzed the given information about the Metro inauguration, specifically focusing on the details provided regarding the connection point between the newly inaugurated stretch and the existing network. This involved identifying th |
| 1 | second | correct | The new Metro stretch connects with the existing network at Vadapalani. To arrive at this conclusion, we analyzed the information provided about the Metro inauguration, specifically focusing on the details given regarding the connection point between the new metro extension and the existing network. This connection is mentioned  |
| 2 | shown | correct | The new Metro stretch connects with the existing network at Vadapalani. To arrive at this answer, I analyzed the given text, focusing on the information about the connection point mentioned near the end of the passage: "the new Metro stretch connects Chennai's western suburbs with the existing network at Vadapallai". This senten |
| 2 | second | correct | The new Metro stretch connects with the existing network at Vadapalani. This answer is derived by identifying the key information about the connection point mentioned in the text - "the new Metro stretch connects Chennai's western suburbs with the existing network at Vadapallai". This indicates that Vadapalani is the station whe |
| 3 | shown | correct | The new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani. To arrive at this answer, I analyzed the given text which states "The new Metro stretch connects Chennai's western outskirts with the existing network at Vadapallai". This sentence clearly indicates that the connection point is Vada |
| 3 | second | correct | The new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani. To arrive at this answer, I analyzed the given text, focusing on the information about the connection point mentioned after mentioning "the new Metro stretch". This clearly indicates that the new Metro stretch connects with the exis |
| 4 | shown | correct | The new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani. To arrive at this answer, I analyzed the given text, focusing on the information about the connection point mentioned in the passage. Specifically, the sentence states "the new Metro stretch connects Chennai's western... with the ex |
| 4 | second | correct | The new Metro stretch connects with the existing network at Vadapalani. This answer is derived by identifying the specific information about the connection point mentioned in the given text, which states "the new Metro stretch connects Chennai's western suburbs with the existing network at Vadapallai". This clearly indicates tha |

### chennai_metro:A39: At which temple did Modi offer prayers?

Gold answer: Jalakandeshwarar Temple

**baseline** (730 words of context, entropy 2.53): 4 correct of 4 answers. Score 0.700 to 0.707, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | At the Jalakandeshwarar Temple. Based on the information provided in the context, Narendra Modi offered prayers at the Jalakandeshwarar temple during his visit to IIT Madras. This conclusion is drawn from the statement that "there, at about 1.40 pm, Modi offered prayers at the Jalakendeshwarar Temple." Therefore, the temple wher |
| 1 | second | correct | At the Jalakandeshwarar Temple. The passage states that Modi offered prayers at the Jalakandeshwarar temple after Vijay accompanied him there. Therefore, the temple where Modi offered prayers is the Jalakandeshwarar. This information can be found in the last sentence of the given text: "There, at about 1.40 pm, Modi offered pray |
| 2 | shown | correct | At the Jalakandeshwarar Temple. Based on the information provided in the context, during the temple visit mentioned in the passage, Prime Minister Narendra Modi offered prayers at the Jalakandeshwarar temple. This conclusion is drawn from the specific statement in the text where it states, "There, at about 1.40 pm, Modi offered  |
| 2 | second | correct | At the Jalakandeshwarar Temple. The passage states that "There, at about 1.40 pm, Modi offered prayers at the Jalakandeshwarar Temples." This clearly indicates that Modi visited the Jalakandeshwarar temple during his visit to IIT Madras. Therefore, the temple where Modi offered prayers is the Jalakandeshwarar Tempple. |

**pruned** (175 words of context, entropy 2.13): 4 correct of 4 answers. Score 0.741 to 0.756, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | In the Jalakandeshwarar Temple. Based on the information provided in the context, during his visit to IIT Madras, Prime Minister Narendra Modi visited the Jalakandeshwarar temple along with Vijay and Arlekar. This temple is mentioned as part of the route taken from Porur to IIT Madras, where Modi offered prayers. Therefore, the  |
| 1 | second | correct | Modi offered prayers at the Jalakandeshwarar Temple. This conclusion is drawn from the information that during his visit to IIT Madras, Modi visited the temple after leaving Porur and before proceeding to the campus. The text states that Vijay and Arlekar accompanied Modi to the temple, indicating that this was an additional sto |
| 2 | shown | correct | Modi offered prayers at the Jalakandeshwarar Temple. This conclusion is drawn from the given text where it states that "Modi offered prayers at the Jalakandeswarar Temple" during his visit to the temple with Vijay. To arrive at this answer, we identified the specific location mentioned in the passage as the place where Modi perf |
| 2 | second | correct | In the Jalakandeshwarar Temple. Based on the information provided in the context, during his visit to IIT Madras, Prime Minister Narendra Modi visited the Jalakandeshwarar temple and offered prayers there. This is evident from the statement that "Modi offered prayers at the Jalakandeshwarar Tempel." Therefore, the temple where M |

### breakfast_scheme:A28: In which month and year was the breakfast programme extended to government-aided primary schools in urban areas?

Gold answer: August 2025

**baseline** (666 words of context, entropy 1.64): 7 correct, 1 false_abstain of 8 answers. Score 0.680 to 0.811, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | false_abstain | To determine the exact month and year when the breakfast programme was extended to government-aided primary schools in urban areas, I would need to consult the most recent information available regarding the timeline of program expansions. However, based on the given text, there isn't explicit mention of such an extension specif |
| 1 | second | correct | According to the information provided, the breakfast programme was expanded to cover government-aided primary schools in urban areas in August 2025. This expansion followed the earlier expansions to corporates and municipal schools in February 2023, all government schools in August 2023, rural government-aided schools in July 20 |
| 2 | shown | correct | In August 2025. This information can be extracted from the last sentence of the given text, which states "By then, the government said 17. 53 lakh children across 34, 987 schools were covered. More recently, coverage of Classes 1 to 5 had reached about 19. 34 lakh students." This indicates that the coverage of Classes 1 to 8 (wh |
| 2 | second | correct | According to the given information, the breakfast programme expanded to government-aided primary schools in urban areas in August 2025. This was part of the latest expansion announced by Tamil Nadu Chief Minister C Joseph Vijay, covering an additional 17.53 lakh children across 34,987 schools. The expansion aimed to improve chil |
| 3 | shown | correct | To determine the specific month and year when the breakfast programme was extended to government-aided primary schools in urban areas, I would need to consult the historical records mentioned in the passage. However, based on the information given: The breakfast programme was expanded to government-aided primary schools (Classes |
| 3 | second | correct | To determine the exact month and year when the breakfast programme was extended to government-aided primary schools in urban areas, I would need to refer to the information provided in the given text. However, based on the details presented, the extension occurred in August 2025. Therefore, the answer is: The breakfast programme |
| 4 | shown | correct | In August 2025. This information can be extracted directly from the given text, specifically in the sentence "By then, the government said 17. 53 lakh children across 34, 987 schools were covered. More recently, coverage of Classes 1 to 5 had reached about 19. 34 lakh students." This indicates that the coverage of Classes 1 to 8 |
| 4 | second | correct | According to the given information, the breakfast programme was expanded to government-aided primary schools in urban areas in August 2025. This was part of a broader expansion that included more than 34,000 students across 44,984 government and government-aided schools. The expansion aimed to provide breakfast to children from  |

**pruned** (212 words of context, entropy 1.23): 8 correct of 8 answers. Score 0.734 to 0.826, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | In August 2025. This answer is derived from the information provided in the context, specifically the statement "By then, the government said 17.53 lakh children across 34,987 schools were covered. More recently, coverage of Classes 1 to 5 had reached about 19.34 lakh students." This indicates that the extension to government-ai |
| 1 | second | correct | The breakfast programme was extended to government-aided primary schools in urban areas in August 2025. According to the information provided, this expansion occurred after the initial launch in August 2023, covering an additional 17.53 lakh children across 34,987 schools. This indicates that the extension took place during the  |
| 2 | shown | correct | In August 2025. This is derived from the information given in the text stating "By then, the government said 17.53 lakh children across 34,987 schools were covered. More recently, coverage of Classes 1 to 5 had reached about 19.34 lakh students." This implies that the extension to government-aided primary schools in urban areas  |
| 2 | second | correct | The Chief Minister's Breakfast Scheme was extended to government-aided primary schools in urban areas in August 2025. According to the given information, this expansion occurred after the previous phases covering different types of schools and regions, indicating it was part of a continuous programmatic development rather than a |
| 3 | shown | correct | In August 2025. According to the given information, the programme extended to government-aided primary schools in urban areas in August 2025. |
| 3 | second | correct | In August 2025. According to the information provided, the breakfast programme for Classes 1 to 5 was extended to cover about 19.34 lakh students in government-aided primary schools in urban areas in August 2025. |
| 4 | shown | correct | The Chief Minister's Breakfast Scheme was extended to government-aided primary schools in urban areas in August 2025. According to the information provided, this expansion occurred after the initial launch in August 2023, covering an additional 17.53 lakh children across 34,987 schools. This extension marked a significant step i |
| 4 | second | correct | In August 2025. To determine the correct answer, I analyzed the information provided in the context regarding the expansion of the breakfast program to government-aided primary schools in urban areas. Specifically, it mentions "government-aided primary schools in urban area" in the sentence "By then, the government said 17. 53 l |

### chennai_metro:A05: In which part of Chennai was the Metro station where Modi and Vijay stood beside each other?

Gold answer: Western Chennai

**baseline** (703 words of context, entropy 2.43): 4 correct of 4 answers. Score 0.725 to 0.727, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Western Chennai The text states that Modi and Vijay stood beside each other at a Metro station in western Chennai. This information is found in the passage describing their interaction at the metro station during the first operational stretch of Chennai Metro Rail's Phase II. The location is specified as western Chennai, indicat |
| 1 | second | correct | Western Chennai The passage states that Modi and Vijay stood beside each other at a Metro station in western Chennai. Therefore, the correct answer is that they stood beside each other at a Metro Station in Western Chennai. |
| 2 | shown | correct | Western Chennai The text states that Modi and Vijay stood beside each other at a Metro station in western Chennai. This is evident from the sentence: "On Sunday, Prime Minister Narendra Modi and Tamil Nadu Chief Minister C Joseph Vijay stood beside each other at [a] Metro station in western Chennai." Therefore, the location of t |
| 2 | second | correct | Western Chennai The location of the Metro station where Modi and Vijay stood beside each other is mentioned in the text as being in the western part of Chennai. Specifically, it states that they stood beside each other at a Metro station in western Chennai. This information is found in the passage discussing their interaction on |

**pruned** (190 words of context, entropy 2.05): 4 correct of 4 answers. Score 0.775 to 0.777, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Western Chennai. Based on the given context, the Metro station where Prime Minister Narendra Modi and Tamil Nadu Chief Minister C Joseph Vijay stood beside each other is located in western Chennai. This information is explicitly stated in the text, indicating that they met at a metro station situated in the western area of Chenn |
| 1 | second | correct | Western Chennai. Based on the given context, the Metro station where Prime Minister Narendra Modi and Tamil Nadu Chief Minister C. Joseph Vijay stood beside each other is located in western Chennai. This information is clearly stated in the text that mentions they "stood beside each other at a Metro station in western Chennai".  |
| 2 | shown | correct | Western Chennai. The Metro station where Prime Minister Narendra Modi and Tamil Nadu Chief Minister C. Joseph Vijay stood beside each other is located in western Chennai. This information can be deduced from the given context, which states that they stood "at a Metro station in western Chennai." |
| 2 | second | correct | Western Chennai. The Metro station where Prime Minister Narendra Modi and Tamil Nadu Chief Minister C. Joseph Vijay stood beside each other is located in the western part of Chennai. This information can be inferred from the given text, which states that they stood "at a Metro station in western Chennai". Therefore, the correct  |

### breakfast_scheme:A03: On which day of the week did Vijay expand the state's free breakfast programme?

Gold answer: Tuesday

**baseline** (726 words of context, entropy 1.93): 3 correct, 1 wrong of 4 answers. Score 0.755 to 0.766, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the specific day of the week Vijay expanded the state's free breakfast programme, we need to analyze the information provided in the context. According to the text, Vijay expanded the scheme on Tuesday. This can be deduced from the sentence: "Tamil Nadu Chief Minister C Joseph Vijay on Tuesday expanded the state's f |
| 1 | second | correct | To determine the day of the week Vijay expanded the state's free breakfast programme, we need to analyze the information given in the context. According to the text, Vijay expanded the scheme on Tuesday. Therefore, the answer is: Vijay expanded the state's free breakfast program on Tuesday. This can be deduced from the statement |
| 2 | shown | correct | To determine the exact day of the week Vijay expanded the state's free breakfast programme, we need to analyze the information provided: 1. The passage mentions that Vijay expanded the scheme on Tuesday. 2. It states that Vijay launched the expanded Perunthalaivar Kamarajar Breakfast Scheme at the Chennai Middle School on Tuesda |
| 2 | second | wrong | To determine the specific day of the week Vijay expanded the state's free breakfast programme, we need to look at the information given in the context. According to the text, "The latest move will bring students of classes 6 to 8 in its fold, adding another 15 lakh children to the programme." This statement indicates that the ex |

**pruned** (220 words of context, entropy 1.55): 3 correct, 1 wrong of 4 answers. Score 0.771 to 0.811, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the exact day of the week on which Vijay expanded the state's free breakfast programme, we need to analyze the information given in the context. According to the text, "Tamil Nadu Chief Minister C Joseph Vijay on Tuesday expanded the state's free breakfast programme". Therefore, the expansion took place on Tuesday.  |
| 1 | second | correct | Tuesday. Based on the information provided in the context, it states that "Tamil Nadu Chief Minister C Joseph Vijay on Tuesday expanded the state's free breakfast programme". Therefore, the expansion took place on Tuesday. |
| 2 | shown | wrong | To determine the specific day of the week Vijay expanded the state's free breakfast programme, we need to identify the date mentioned in the given text. The passage states that "Until Friday afternoon, even Gandhi's lunch with Vijay had been uncertain." This indicates that the expansion occurred on a Friday. Therefore, the corre |
| 2 | second | correct | According to the given text, C. Joseph Vijay expanded the state's free breakfast programme on Tuesday. The passage states "On Tuesday" in relation to the expansion announcement. Therefore, the correct answer is: C. Joseph Vijay expanded the state’s free breakfast programme on Tuesday. |

### sitharaman_investment:A11: What was Gross Fixed Capital Formation growth in the first quarter of 2025-26?

Gold answer: 5.8%

**baseline** (637 words of context, entropy 0.55): 3 correct, 3 false_abstain, 2 wrong of 8 answers. Score 0.847 to 0.916, Not Confident on 1 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | false_abstain | To determine the Gross Fixed Capital Formation growth in the first quarter of 2025-26, I would need to subtract the value given for the second quarter (April-June) from the value given for the first quarter (January-March). However, this information is not available in the provided text. Therefore, based solely on the informatio |
| 1 | second | correct | In the first quarter of 2025-26, Gross Fixed Capital Formation (GFCF) growth was 5.8%. This information is derived from the text which states that without adjusting for inflation, or in nominal terms, GFCF growth in April-June was a sharp 20.4%, helping increase its share in GDP to 34.3%. It also mentions that the first quarter  |
| 2 | shown | wrong | To determine the Gross Fixed Capital Formation growth in the first quarter of 2025-26, we would need to look at the specific data provided in the context regarding the GDP growth rates mentioned earlier. However, based on the information given: Without adjusting for inflation, or in nominal terms, Gross Fixed Capital Formation g |
| 2 | second | false_abstain | To determine the Gross Fixed Capital Formation growth in the first quarter of 2025-26, we would need to look at specific economic data related to this period. However, based on the information provided in the context, we know that the GDP grew at an unexpectedly fast rate of 7.8% in the April-June quarter, which was aided by a s |
| 3 | shown | correct | In the first quarter of 2025-26, Gross Fixed Capital Formation (GFCF) growth was 5.8%. This information is derived from the given text which states "Without adjusting for inflation, or in nominal terms, GFCF growth in April-June was a sharp 20.4%, helping increase its share in GDP to 34.3%" and "It stood at 31.4% in April-June 2 |
| 3 | second | false_abstain | To determine the Gross Fixed Capital Formation (GFCF) growth in the first quarter of 2025-26, I would need to subtract the value given for the second quarter of 2025 from the value given for the first quarter of 2016. However, the information provided does not include this specific figure. Therefore, based solely on the details  |
| 4 | shown | correct | In the first quarter of 2025-26, Gross Fixed Capital Formation (GFCF) growth was 5.8%. This information is derived from the given text which states that without adjusting for inflation, or in nominal terms, GFCF growth in April-June was a sharp 20.4%, helping increase its share in GDP to 34.3%. The context also mentions that GFC |
| 4 | second | wrong | To determine the Gross Fixed Capital Formation (GFCF) growth in the first quarter of 2025-26, we would need to look at specific economic data for that period. However, based on the information provided in the context, we know that GFCF growth in the April-June quarter was a sharp 20.4% without adjusting for inflation, which help |

**pruned** (236 words of context, entropy 0.17): 7 correct, 1 false_abstain of 8 answers. Score 0.904 to 0.908, Not Confident on 0 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | 5.8% The Gross Fixed Capital Formation growth in the first quarter of 2025-26 was 5.8%. This information can be found in the given text which states "without adjusting for inflation, or in nominal terms, GFCF growth in April-June was a sharp 20.4%, helping increase its share in GDP to 34.3%" referring specifically to the period  |
| 1 | second | correct | 5.8% Based on the information provided in the context, there seems to be a discrepancy between the GDP growth rate mentioned earlier and the Gross Fixed Capital Formation (GFCF) growth rate given in the question. The GDP growth rate for the April-June quarter was reported as 7.8%, while the GFCF growth rate was stated as 5.8% fo |
| 2 | shown | correct | 5.8% The Gross Fixed Capital Formation growth in the first quarter of 2025-26 was 5.8%. This information can be found in the given text where it states "without adjusting for inflation, or in nominal terms, GFCF growth in April-June was a sharp 20.4%, helping increase its share in GDP to 34.3%." However, the specific value asked |
| 2 | second | correct | To determine the Gross Fixed Capital Formation growth in the first quarter of 2025-26, I would need to subtract the value from the previous quarter mentioned in the given text, which is 5.8%. Therefore, the Gross Fixed Capital Formation growth in Q1 2025-2026 was approximately 5.8%. However, since this information isn't availabl |
| 3 | shown | correct | 5.8% The Gross Fixed Capital Formation (GFCF) growth in the first quarter of 2025-26 was 5.8%. This information can be found in the given context where it states that without adjusting for inflation, or in nominal terms, GFCF growth in April-June was a sharp 20.4%, but this refers to the period from April-June 2025 rather than t |
| 3 | second | false_abstain | To determine the Gross Fixed Capital Formation growth in the first quarter of 2025-26, we would need to look up specific figures from reliable sources such as official government reports or economic databases. However, based on the information provided in the given text, there is no mention of the Gross Fixed Capital Formation g |
| 4 | shown | correct | To determine the Gross Fixed Capital Formation growth in the first quarter of 2025-26, I would need to subtract the value from the previous quarter mentioned in the text, which is 5.8%. Therefore, the Gross Fixed Capital Formation growth in April-June 2025 was 11.9% - 5.8% = 6.1%. However, since this information is not available |
| 4 | second | correct | To answer this question, I'll start by identifying relevant information from the given text: 1. The passage mentions that in the April-June quarter, India's GDP grew at an unexpectedly fast rate of 7.8%. 2. It also states that Gross Fixed Capital Formation (GFCF) growth in April-June was a sharp 11.9% growth compared with 5.8% g |

### breakfast_scheme:A29: How many children did the government say were covered across 34,987 schools?

Gold answer: 17.53 lakh

**baseline** (621 words of context, entropy 0.74): 4 correct of 4 answers. Score 0.830 to 0.916, Not Confident on 1 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the state government, the expansion covers 17.53 lakh children across 34,987 schools. |
| 1 | second | correct | According to the state government, the expansion covered 17.53 lakh children across 34,987 schools. |
| 2 | shown | correct | According to the state government, the expansion covered 17.53 lakh children across 34,987 schools. The program has grown substantially since 2022, when it initially covered around 1.14 lakh children in 1,545 schools. As of the most recent update, the program aims to cover approximately 34.64 lakh students across 44,984 governme |
| 2 | second | correct | According to the state government, the expansion covered 17.53 lakh children across 34,987 schools. The program has grown substantially since 2022, expanding to cover more schools and increasing student enrollment in various age groups. The government aims to improve children's nutritional status, attendance, and concentration t |

**pruned** (182 words of context, entropy 0.37): 4 correct of 4 answers. Score 0.921 to 0.923, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the state government, they said that 17.53 lakh children across 34,987 schools were covered. This information was stated when the government announced the expansion of the free breakfast scheme in February 2023. The number increased further with subsequent expansions reaching up to 34.64 lakh students in Classes 1 t |
| 1 | second | correct | According to the information provided, the government stated that 17.53 lakh children across 34,987 schools were covered by the time of the most recent expansion in August 2025. This figure represents the number of children who received breakfast through the program during this period. |
| 2 | shown | correct | According to the information provided, the government stated that 17.53 lakh children across 34,987 schools were covered by the time the program was fully implemented. This figure represents the extent of coverage when the entire expansion was completed. |
| 2 | second | correct | According to the information provided, the government stated that 17.53 lakh children across 34,987 schools were covered by the time of the most recent expansion. This figure was achieved through various stages of school inclusion, including corporation and municipal schools in February 2023, government schools in August 2023, r |

### chennai_metro:A06: For how many years was Chennai Metro Rail's Phase II in the making?

Gold answer: Six years

**baseline** (660 words of context, entropy 1.43): 8 correct of 8 answers. Score 0.825 to 0.846, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Six years. Based on the information provided in the context, which states that "it was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This indicates that the entire Phase II project took six years to complete. |
| 1 | second | correct | Six years. Based on the information provided in the context, it states that "it was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This clearly indicates that the Phase II of Chennai Metro Rail took six years to complete. |
| 2 | shown | correct | Six years. Based on the information provided in the context, it states that the Chennai Metro Rail's Phase II project took six years to complete. This aligns with the statement made earlier in the text which mentions that the project was "six years in the making". Therefore, the correct answer is that Chennai Metro Rail's Phase  |
| 2 | second | correct | Six years. Based on the information provided in the context, Chennai Metro Rail's Phase II project took six years to complete. Specifically, the passage states: "It was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This indicates that the entire Phase II proj |
| 3 | shown | correct | Six years. Based on the information provided in the context, it states that the Chennai Metro Rail's Phase II project was "a project six years in the making". This indicates that the entire duration of the Phase II construction took six years. Therefore, the correct answer is that Chennai Metro Rail's Phase II was in the making  |
| 3 | second | correct | Six years. Based on the information provided in the context, Chennai Metro Rail's Phase II project took six years to complete. This can be inferred from the statement: "It was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." The phrase "six years in the making"  |
| 4 | shown | correct | Six years. Based on the information provided in the context, it states that "it was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This clearly indicates that the Phase II of Chennai Metro Rail took six years to complete. Therefore, the correct answer is that  |
| 4 | second | correct | Six years. Based on the information provided in the context, Chennai Metro Rail's Phase II project was described as being "six years in the making". This indicates that the entire duration of construction and preparation for this particular rail expansion took approximately six years. |

**pruned** (160 words of context, entropy 1.09): 8 correct of 8 answers. Score 0.833 to 0.881, Not Confident on 1 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Six years. Based on the information provided in the context, it is stated that "the project [Chennai Metro Rail's Phase II] was six years in the making". This indicates that the construction and development of the Chennai Metro Rail's Phase II took six years from its inception until completion. Therefore, the correct answer to t |
| 1 | second | correct | Six years. Based on the information provided in the context, it is stated that "it was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." Therefore, Chennai Metro Rail's Phase II has been in the making for six years. This conclusion is drawn from the fact that the |
| 2 | shown | correct | Six years. Based on the information provided in the context, Chennai Metro Rail's Phase II has been in the making for six years. This can be inferred from the statement "it was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." The phrase "six years in the making" |
| 2 | second | correct | Six years. Based on the information provided in the context, it is stated that "it was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This indicates that the Phase II of Chennai Metro Rail took six years to complete from its inception until its official openin |
| 3 | shown | correct | Six years. Based on the information provided in the context, it is stated that "it was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This indicates that the entire Phase II project took six years from its inception until completion. |
| 3 | second | correct | Six years. Based on the information provided in the context, it is stated that "it was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This clearly indicates that the Phase II of Chennai Metro Rail took six years to complete from its inception until its initial |
| 4 | shown | correct | Six years. Based on the information provided in the context, it is stated that "the project [Chennai Metro Rail's Phase II] was six years in the making." This indicates that the construction and development of Phase II of the Chennai Metro Rail system took approximately six years from its inception until completion. |
| 4 | second | correct | Six years. Based on the information provided in the context, it is stated that "the project six years in the making" refers to Chennai Metro Rail's Phase II. Therefore, the metro project has been in development for six years. This duration aligns with the timeline mentioned in the text where the project started as early as 2018  |

### breakfast_scheme:A19: About how many children did the first phase of the Chief Minister's Breakfast Scheme cover?

Gold answer: About 1.14 lakh

**baseline** (649 words of context, entropy 0.84): 4 correct of 4 answers. Score 0.865 to 0.879, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | According to the given information, the first phase of the Chief Minister's Breakfast Scheme covered approximately 1.14 lakh children in 1,545 schools at a cost of Rs 33.56 crore. This figure represents the initial scale of the program during its introduction in 2022. The scheme aimed to provide nutritious food to children in Cl |
| 1 | second | correct | The first phase of the Chief Minister's Breakfast Scheme covered about 1.14 lakh children in 1,545 schools at a cost of Rs 33.56 crore. This information can be found in the given context, specifically in the sentence "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered |
| 2 | shown | correct | According to the given information, the first phase of the Chief Minister's Breakfast Scheme covered approximately 1.14 lakh children in 1,545 schools at a cost of Rs 33.56 crore. This initial phase aimed to provide food assistance to children in Classes 1 to 5 during the first anniversary of the DMK government's introduction of |
| 2 | second | correct | According to the given context, the first phase of the Chief Minister's Breakfast Scheme covered approximately 1.14 lakh children in 1,545 schools at a cost of Rs 33.56 crore. This information was mentioned in relation to the announcement made by M K Stalin in 2022, which was the first year of his government. |

**pruned** (221 words of context, entropy 0.51): 4 correct of 4 answers. Score 0.912 to 0.918, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | To determine the number of children covered during the first phase of the Chief Minister's Breakfast Scheme, we need to calculate the total number of children who participated in the program based on the information provided: 1. The first phase covered approximately 1.14 lakh (or 1,14,000) children. 2. This figure is given as pa |
| 1 | second | correct | 1.14 lakh children. To provide a detailed explanation, let's break down the information given: 1. The Chief Minister's Breakfast Scheme was announced on May 7, 2022. 2. It initially covered children in Classes 1 to 5. 3. In its first phase, it covered approximately 1.14 lakh children in 1,545 schools. 4. This phase started on Se |
| 2 | shown | correct | 1.14 lakh children. Based on the information provided in the context, it is stated that the first phase of the Chief Minister's Breakfast Scheme covered approximately 1.14 lakh children in 1,545 schools. This figure represents the initial scope of the program during its inaugural year in 2022. Therefore, the number of children c |
| 2 | second | correct | To determine the number of children covered in the first phase of the Chief Minister's Breakfast Scheme, we need to calculate the total number of children who received meals during its initial rollout. According to the information provided, the first phase of the scheme covered approximately 1.14 lakh (or 1,14,000) children in 1 |

### breakfast_scheme:A18: On what date did Stalin announce the Chief Minister's Breakfast Scheme?

Gold answer: May 7, 2022

**baseline** (732 words of context, entropy 1.15): 4 correct of 4 answers. Score 0.858 to 0.867, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | May 7, 2022. Based on the information provided in the context, Stalin announced the Chief Minister's Breakfast Scheme on May 7, 2012. This can be determined from the statement "Announced by Stalin on May 7, 2122". Therefore, the correct answer is: On May 7, 2002, Stalin announced the Chief Minister's breakfast scheme. This answe |
| 1 | second | correct | To determine the exact date when M.K. Stalin announced the Chief Minister's Breakfast Scheme, I need to identify the specific information provided in the context regarding the announcement date. According to the text, Stalin announced the scheme on May 7, 2022. Therefore, the correct answer is: M. K. Stalin announced the Chief M |
| 2 | shown | correct | May 7, 2022. Based on the information provided in the context, Stalin announced the Chief Minister's Breakfast Scheme on May 7, 2012 (the year 2022 mentioned refers to the year following the announcement). This can be inferred from the statement "Announced by Stalin on May 7, 2o22". Therefore, the correct answer is: Stalin annou |
| 2 | second | correct | May 7, 2022. Based on the information provided in the context, Stalin announced the Chief Minister's Breakfast Scheme on May 7, 2012. This can be inferred from the statement "Announced by Stalin on May 7, 2o22". Therefore, the correct answer is: On May 7, 2002, Stalin announced the Chief Minister's breakfast scheme. This conclus |

**pruned** (212 words of context, entropy 0.82): 4 correct of 4 answers. Score 0.876 to 0.905, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | In 2022, Stalin announced the Chief Minister's Breakfast Scheme on May 7th. This information is derived from the given context, which states "Announced by Stalin on May 7, 2022". To arrive at this conclusion, I carefully examined the relevant sentence fragment within the text, focusing specifically on the date mentioned alongsid |
| 1 | second | correct | In 2022, Stalin announced the Chief Minister's Breakfast Scheme on May 7th. This information is derived from the given context, which states "Announced by Stalin on May 7, 2022". To arrive at this conclusion, I carefully examined the details provided in the context regarding the announcement date of the scheme. Specifically, it  |
| 2 | shown | correct | In 2022, on the first anniversary of his government, Stalin announced the Chief Minister's Breakfast Scheme for children in Classes 1 to 5. The announcement was made on May 7, 2022. This information is derived from the given context, which states that the scheme was introduced by Stalin on May 7, 2 |
| 2 | second | correct | In 2022, on May 7, 2022, Stalin announced the Chief Minister's Breakfast Scheme for children in Classes 1 to 5. To arrive at this answer, I identified the key information in the given text which stated "Stalin announced the scheme on May 7, 2 |

### chennai_metro:A44: According to Modi, which Tamil Nadu leaders did he interact with while he was a Chief Minister?

Gold answer: Karunanidhi and Jayalalithaa

**baseline** (736 words of context, entropy 3.91): 4 wrong of 4 answers. Score 0.561 to 0.571, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | wrong | While serving as Chief Minister of Tamil Nadu, Modi interacted with several prominent politicians including Jayalalithaa, O Panneerselvam, E Palaniswami, MK Stalin, and Joseph Vijay. These interactions were part of his efforts to build relationships and influence during his tenure as the Prime Minister. Specifically, Modi highli |
| 1 | second | wrong | Based on the information provided, during his tenure as Chief Minister of Tamil Nadu, Modi interacted with several prominent figures including Jayalalithaa, O Panneerselvam, E Palaniswami, MK Stalin, and Joseph Vijay. Specifically, Modi mentioned interacting with these individuals while serving as the Chief Minister of Tamil Nad |
| 2 | shown | wrong | While serving as Chief Minister of Tamil Nadu, Modi interacted with several prominent figures including Jayalalithaa, O Panneerselvam, E Palaniswami, MK Stalin, and Joseph Vijay. These interactions were significant enough to place Modi alongside these individuals during his tenure as Prime Minister, indicating the personal popul |
| 2 | second | wrong | While serving as Chief Minister of Tamil Nadu, Modi interacted with several prominent figures including Jayalalithaa, O Panneerselvam, E Palaniswami, MK Stalin, and Joseph Vijay. These interactions were significant enough to place Modi in a position where he was seen as working closely with these individuals, particularly during |

**pruned** (189 words of context, entropy 3.61): 4 correct of 4 answers. Score 0.581 to 0.590, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Based on the information provided, Modi interacted with Karunanidhi, Jayalalithaa, O Panneerselvam, E Palaniswami, and MK Stalin as a Chief Minister. The passage states that when Modi became Prime Minister, he worked with these individuals along with CM Joseph Vijay. Therefore, according to Modi, he interacted with Karunanidhi ( |
| 1 | second | correct | Based on the information provided, Modi interacted with Karunanidhi, Jayalalithaa, O Panneerselvam, E Palaniswami, and MK Stalin as a Chief Minister. The passage mentions that when Modi became Prime Minister, he worked with these individuals along with CM Joseph Vijay. Therefore, according to Modi, he interacted with Karunanidhi |
| 2 | shown | correct | Based on the information provided, Modi interacted with Karunanidhi, Jayalalithaa, O Panneerselvam, E Palaniswami, and MK Stalin as a Chief Minister. The passage states that when Modi became Prime Minister, he worked with these individuals, indicating his interactions with them as a Chief Minister. Therefore, according to Modi,  |
| 2 | second | correct | Based on the information provided, Modi interacted with Karunanidhi, Jayalalithaa, O Panneerselvam, E Palaniswami, and MK Stalin as a Chief Minister. The passage states that when Modi became Prime Minister, he worked with these individuals along with CM Joseph Vijay. Therefore, according to Modi, he interacted with Karunanidhi ( |

### chennai_metro:A14: Around what time did Vijay leave his Neelankarai residence on Sunday?

Gold answer: Around 10.30 am

**baseline** (706 words of context, entropy 1.48): 7 correct, 1 wrong of 8 answers. Score 0.807 to 0.830, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Based on the information provided in the context, Vijay left his Neelankarai residence around 10:30 AM on Sunday. This can be inferred from the statement: "Vijay, who had left his Neelankarai [residence] around 10.30 am". Therefore, Vijay departed his Neelankarai residence at approximately 10:30 AM. |
| 1 | second | correct | Based on the information provided, Vijay left his Neelankarai residence around 10:30 AM on Sunday. This can be inferred from the statement that "Vijay, who had left his Neelankarai [residence] around 10.30 am" after hosting Rahul Gandhi for lunch at his home earlier in the day. |
| 2 | shown | correct | Based on the information provided, Vijay left his Neelankarai residence around 10:30 am on Sunday. This can be inferred from the context stating that Vijay received Modi at the airport around 11:10 am after arriving in Chennai at approximately 11:10 am. Given that Vijay received Modi, it logically follows that he must have depar |
| 2 | second | wrong | To determine when Vijay left his Neelankarai residence on Sunday, we need to compare the information given in the text regarding his arrival at the airport and his departure from Porur. According to the passage, Modi arrived at the airport around 11:10 AM, while Vijay departed from Porur around 1:40 PM. Therefore, Vijay must hav |
| 3 | shown | correct | Based on the information provided in the context, Vijay left his Neelankarai residence around 10.30 am on Sunday. This can be inferred from the statement: "Vijay, who had left his Neelankarai [residence] around 10.30 AM, received him at the airport with a shawl, bouquet and handshake." Therefore, Vijay departed from his Neelanka |
| 3 | second | correct | Based on the information provided, Vijay left his Neelankarai residence around 10:30 am on Sunday. This can be inferred from the context stating that Vijay received Modi at the airport around 11:10 am after arriving in Chennai at approximately 11:10 am. Since Vijay arrived at the airport shortly before Modi, it logically follows |
| 4 | shown | correct | Based on the information provided, Vijay left his Neelankarai residence around 10:30 am on Sunday. This can be inferred from the statement: "Vijay, who had left his Neelankarai residential area around 10:30 AM, received him at the airport with a shawl, bouquet and handshake." The passage indicates that Vijay arrived at the airpo |
| 4 | second | correct | Around 10.30 am. The information provided states that Vijay received Modi at the airport with a shawl, bouquet and handshake after leaving his Neelankarai residence around 10.30 am. Therefore, Vijay left his Neelankarai residence at approximately 10.30 am on Sunday. To arrive at this conclusion, we need to subtract the duration  |

**pruned** (184 words of context, entropy 1.18): 8 correct of 8 answers. Score 0.855 to 0.871, Not Confident on 0 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Around 10.30 am. Vijay left his Neelankarai residence around 10.30 am on Sunday. This information is derived from the given context which states that "Vijay, who had left his Neelankarai resident... received him at the airport". Therefore, Vijay departed from his home before arriving at the airport, indicating he left sometime a |
| 1 | second | correct | Around 10.30 am. Vijay left his Neelankarai residence around 10.30 am on Sunday. This information is derived from the context provided, which states that "Vijay, who had left his Neelankarai residency around 10.30 AM" when he received Modi at the airport. The rest of the passage describes subsequent events without mentioning any |
| 2 | shown | correct | Around 10.30 am. Vijay left his Neelankarai residence around 10.30 am on Sunday morning. This information is derived from the given context which states that "Vijay, who had left his Neelankarai residency around 10.30 AM" when he received Modi at the airport. The rest of the passage describes how Vijay and Modi interacted during |
| 2 | second | correct | Around 10.30 am. Vijay left his Neelankarai residence around 10.30 am on Sunday. This information is derived from the given context which states that "Vijay, who had left his Neelankarai residency around 10.30 AM" before receiving Modi at the airport. The rest of the passage describes events leading up to this departure and subs |
| 3 | shown | correct | Around 10.30 am. Vijay left his Neelankarai residence around 10.30 am on Sunday morning as per the given context. The passage states that "Vijay, who had left his Neelankarai residency around 10.30 AM" before receiving Modi at the airport. This indicates that Vijay departed from his home location shortly after 10:30 AM on Sunday |
| 3 | second | correct | Around 10.30 am. Vijay left his Neelankarai residence around 10.30 am on Sunday. This information is derived from the given context, which states that "Vijay, who had left his Neelankarai residency around 10.30 AM, received him at the airport with a shawl, bouquet and handshake." Therefore, Vijay departed from his home at this s |
| 4 | shown | correct | Around 10.30 am. Vijay left his Neelankarai residence around 10.30 am on Sunday. This information is derived from the given context which states that "Vijay, who had left his Neelankarai resident around 10.30am". The rest of the passage describes events related to Modi's visit to Tamil Nadu and subsequent activities involving Vi |
| 4 | second | correct | Around 10.30 am. Vijay left his Neelankarai residence around 10.30 am on Sunday according to the given context. This information is derived from the statement "Vijay, who had left his Neelankarai resident around 10.30am". The rest of the passage describes events that occurred after this departure, such as Modi's arrival at the a |

### chennai_metro:A47: What words appeared on the placards carrying Vijay's photograph at the IIT Madras event?

Gold answer: "Next Prime Minister"

**baseline** (701 words of context, entropy 2.04): 4 correct of 4 answers. Score 0.740 to 0.752, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Some placards carried Vijay's photograph and the words "next Prime Minister". The placards were part of a larger demonstration where TVK cadres held up banners during Modi's speech at the IIT Madras event, indicating support for Vijay's leadership despite his current role as Chief Minister of Tamil Nadu. This gesture reflects on |
| 1 | second | correct | The placards carried Vijay's photograph and the words "next Prime Minister". This information can be found in the given text where it states, "some held placards carrying Vijay's photograph and the words 'next Prime Minister', a formulation that has already caused unease within Congress." |
| 2 | shown | correct | Some placards carried Vijay's photograph and the words "next Prime Minister". The placards were held during the event where TVK cadres blew the party's whistles as Modi spoke. These placards contained the phrase "next Prime Minister" which has already caused unease within the Congress party. The placards symbolized the potential |
| 2 | second | correct | The placards carried Vijay's photograph and the words "next Prime Minister". This information can be found in the given text where it states that some attendees held placards carrying Vijay's photograph and the phrase "next Prime Minister" which has already caused unease within Congress. |

**pruned** (220 words of context, entropy 1.74): 4 correct of 4 answers. Score 0.795 to 0.799, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The placards carried the words "Next Prime Minister" at the IIT Madras event. This information is derived from the given context which states that some attendees held placards with Vijay's photograph and the phrase "Next Prime Minister". |
| 1 | second | correct | Some held placards carrying Vijay's photograph and the words "next Prime Minister". Based on the given context, it is mentioned that at the IIT Madras event, some individuals held placards featuring Vijay's photograph along with the phrase "next Prime Minister" which has already caused unease within the Congress party. This indi |
| 2 | shown | correct | Some held placards carrying Vijay's photograph and the words "next Prime Minister". Based on the information provided in the context, it is stated that some individuals holding placards carried Vijay's photograph along with the phrase "next Prime Minister" during the event at IIT Madras. This indicates that these placards were l |
| 2 | second | correct | Some placards carried Vijay's photograph with the words "next Prime Minister". This information is derived from the given text which mentions that some protesters held placards carrying Vijay's photograph and the phrase "next Prime Minister" during the event at IIT Madras. The exact wording of these placards isn't specified but  |

### breakfast_scheme:A12: About how many students in Classes 1 to 8 will receive breakfast after the expansion?

Gold answer: About 34.64 lakh

**baseline** (697 words of context, entropy 1.15): 4 correct of 4 answers. Score 0.850 to 0.865, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Approximately 34. 64 lakh students in Classes 1 to 8 across 44, 984 government and government-aided schools will receive breakfast after the expansion. This information can be derived from the statement "With the latest expansion, about 34. 64 lakhs students in Classes 1 to 7 across 44, 978 government and government-aided school |
| 1 | second | correct | Approximately 34. 64 lakh students in Classes 1 to 8 across 44, 984 government and government-aided schools will receive breakfast after the expansion. This answer directly addresses the question asked, providing the exact number of students expected to benefit from the expanded breakfast program. The information given includes  |
| 2 | shown | correct | According to the information provided, approximately 34.64 lakh (or 34,64,000) students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast after the expansion. This figure includes both primary and secondary school students. The expansion aims to cover more than 15 million students, wh |
| 2 | second | correct | According to the information provided, approximately 34.64 lakh (34,64,000) students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast after the expansion. This includes students from Classes 6 to 8 as well. The expansion aims to cover more students and provide better nutrition throug |

**pruned** (194 words of context, entropy 0.86): 4 correct of 4 answers. Score 0.891 to 0.898, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Approximately 34. 64 lakh students in Classes 1 to 8 across 44, 984 government and government-aided schools will receive breakfast after the expansion. The expansion includes students from Classes 6 to 8, bringing the number of students receiving breakfast to approximately 34. 64 million. This is based on the information provide |
| 1 | second | correct | Approximately 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast after the expansion. The expansion includes students from Classes 6 to 8, bringing the number of students receiving breakfast to approximately 34.64 lakh. This is based on the information provided in t |
| 2 | shown | correct | According to the information provided, approximately 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast after the expansion. This includes both Classes 1 to 5 and Classes 6 to 8. The expansion allocates Rs 724 crore for this program. |
| 2 | second | correct | Approximately 34. 64 lakh students in Classes 1 to 8 across 44, 984 government and government-aided schools will receive breakfast after the expansion. The expansion will cover approximately 34. 64 million students in Classes 1 to 12 across 44, 964 government and government-aided secondary schools. This includes 15. 30 lakh stud |

### chennai_metro:A08: Whom did Vijay host for lunch on Saturday?

Gold answer: Rahul Gandhi

**baseline** (706 words of context, entropy 0.50): 4 correct of 4 answers. Score 0.913 to 0.937, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Gandhi The passage states that Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neelankarai home on Saturday. Therefore, the correct answer is that Vijay hosted Rahul Gandhi for lunch on Saturday. |
| 1 | second | correct | Gandhi The text states that Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neelankarai home on Saturday. Therefore, the person Vijay hosted for lunch on Saturday was Gandhi. |
| 2 | shown | correct | Gandhi The passage states that Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neelankarai home on Saturday. Therefore, the person Vijay hosted for lunch on Saturday was Gandhi. |
| 2 | second | correct | According to the text, Vijay hosted Rahul Gandhi for lunch at his Neelankarai home on Saturday. This was part of the unusual sequence of events described in the passage, where Vijay hosted the Leader of the Opposition in the Lok Sabha before receiving Prime Minister Narendra Modi. The text mentions that this meeting marked a sig |

**pruned** (206 words of context, entropy 0.22): 4 correct of 4 answers. Score 0.913 to 0.970, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Vijay hosted Rahul Gandhi for lunch on Saturday at his Neelankarai home. This interaction marked the beginning of what turned out to be an unusual political weekend for Vijay, as he subsequently received Modi at the airport and traveled with him on the Metro. The article highlights how this sequence of events, despite its unusua |
| 1 | second | correct | Rahul Gandhi. Based on the given context, Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neelankarai home on Saturday. This information is clearly stated in the passage, making Rahul Gandhi the person Vijay hosted for lunch that day. |
| 2 | shown | correct | Rahul Gandhi. Based on the given context, Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neelankarai home on Saturday. This information is explicitly stated in the text provided. |
| 2 | second | correct | Rahul Gandhi. Based on the given context, Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neelankarai home on Saturday. This information is clearly stated in the text, making "Rahul Gandhi" the correct answer to whom Vijay hosted for lunch on Saturday. |

## Unanswerable, score rises under pruning

### breakfast_scheme:U10: How many calories does each serving under the breakfast scheme provide?

**baseline** (682 words of context, entropy 3.54): 8 answers, to be read. Score 0.533 to 0.576, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Each serving provides approximately 100 calories. This information can be inferred from the passage which states "On some days, rava or semiya kesari" (rice porridge) was served during the scheme, indicating that each serving likely contains around 100 calories based on common knowledge of typical breakfast foods like rice porri |
| 1 | second |  | Each serving provides approximately 200 calories. This information can be inferred from the text which states "Announced by Stalin on May 7, 2022, on the first anniversary of his government, the scheme's first phase covered about 1.14 lakh children in 1,545 schools at a cost of Rs 33.56 crore. The programme was launched that Sep |
| 2 | shown |  | Each serving provides approximately 150 calories according to the information given. This can be inferred from the fact that the scheme includes items like "kichadi" (a dish made from rice and lentils) which typically contains around 150 calories per portion. However, without specific calorie counts for all dishes mentioned, we  |
| 2 | second |  | Each serving provides approximately 100 calories. This information can be inferred from the passage which states "On some days, rava or semiya kesari" (rice porridge) is served, and notes that the menu includes "vegetable biryani; tomato, lemon and tamarind rice; and masala eggs." Given these details, we can deduce that each ser |
| 3 | shown |  | To determine how many calories each serving provides, we would need more specific information about the types of food served and their caloric content. However, based on the given text, there is no explicit mention of the calorie count per serving. Therefore, I cannot accurately calculate the number of calories per serving witho |
| 3 | second |  | Each serving under the breakfast scheme provides approximately 100 calories. This information can be inferred from the text which states "On some days, rava or semiya kesari" and mentions that these dishes are part of the rotating menu. Since rava or semiya kesari typically contains around 100 calories per serving, we can conclu |
| 4 | shown |  | To determine how many calories each serving provides, we would need to look at the specific recipes listed in the program, such as upma, kichadi, pongal, and rava or semiya kesari. However, without access to those details, I cannot accurately calculate the number of calories per serving based solely on the information given. The |
| 4 | second |  | To determine how many calories each serving provides, we would need to look specifically at the dietary information or nutritional content of the specific dishes mentioned in the program, such as upma, kichadi, pongal, and rava or semiya kesari. Without detailed calorie counts for these individual dishes, it's impossible to accu |

**pruned** (180 words of context, entropy 2.15): 8 answers, to be read. Score 0.651 to 0.741, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The information provided does not specify how many calories each serving provides. To determine this, we would need more detailed nutritional data about the specific foods being served during the breakfast scheme. Based solely on the given context, it is impossible to accurately calculate the number of calories per serving witho |
| 1 | second |  | Each serving provides approximately 400 calories. The information states that "such programmes improved Body Mass Index among participating children", which implies an increase in caloric intake through these nutrition interventions. To calculate the exact number of calories per serving requires more specific nutritional data ab |
| 2 | shown |  | The context mentions that the nutritional interventions include providing 50 grams of millet ladoos twice a day to primary school children in Ariyalur and 100 grams of cookies and chikki daily to malnourished children in Perambalur. However, it does not specify how many calories these servings provide. To determine this, we woul |
| 2 | second |  | The context does not specify how many calories each serving provides. To determine this, we would need additional information about the nutritional content of the millet ladoos, cookies, chikki, eggs, bananas, and other food items mentioned in the passage. Therefore, based solely on the given information, it is impossible to acc |
| 3 | shown |  | The context does not specify how many calories each serving provides. To determine this information, we would need more detailed nutritional data about the specific foods served during the breakfast scheme. Based solely on the given text, it is impossible to accurately calculate the number of calories per serving without additio |
| 3 | second |  | The context mentions that the nutritional intervention programs provided different amounts of food based on age groups. For example, primary school children in Ariyalur received 50 grams of millet ladoo twice a day, which is likely a small portion size. Malnourished children in Perambalur received 100 grams of cookies and chikki |
| 4 | shown |  | The information provided does not specify how many calories are in each serving of the breakfast scheme. To determine this, we would need additional data about the nutritional content of the food being served. Based solely on the given text, it is impossible to accurately answer how many calories are in each serving. Therefore,  |
| 4 | second |  | The context does not specify how many calories each serving provides. To determine this information, we would need additional details about the nutritional content of the millet ladoos and other food items mentioned in the passage. Therefore, based solely on the given text, it is impossible to accurately state the number of calo |

### breakfast_scheme:U23: How many kitchens prepare the breakfasts across Tamil Nadu?

**baseline** (706 words of context, entropy 3.53): 8 answers, to be read. Score 0.542 to 0.606, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided, approximately 44,984 kitchens prepare the breakfasts across Tamil Nadu. This can be inferred from the statement "With the latest expansion, about 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast." The number 44,984 represents the |
| 1 | second |  | To determine how many kitchens prepare the breakfasts across Tamil Nadu, we need to analyze the information given in the text. According to the passage, "With the latest expansion, about 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast". This indicates that there  |
| 2 | shown |  | To determine how many kitchens prepare the breakfasts across Tamil Nadu, we need to analyze the information given in the text. According to the passage, "With the latest expansion, about 34. 64 lakh students in Classes 1 to 8 across 44, 984 government and government-aided schools will receive breakfast, at a total allocation of  |
| 2 | second |  | Based on the information provided, the number of kitchens preparing breakfasts across Tamil Nadu cannot be determined conclusively from the given text. The passage mentions expansions and allocations but does not provide specific details about the number of kitchens involved in the program. To accurately answer this question, mo |
| 3 | shown |  | To determine how many kitchens prepare the breakfasts across Tamil Nadu, we would need to analyze the information provided in the given text. However, the text does not provide specific details about the number of kitchens involved in preparing the breakfasts. Therefore, based solely on the information given, I cannot accurately |
| 3 | second |  | To determine how many kitchens prepare the breakfasts across Tamil Nadu based on the given information, we need to analyze the details provided: 1. **Expansion Details**: The article mentions that the breakfast scheme has been expanded to cover students from Classes 6 to 8 in government and government-aided schools. 2. **School  |
| 4 | shown |  | To determine how many kitchens prepare the breakfasts across Tamil Nadu based on the given information, we need to analyze the details provided: 1. **Expansion Details**: The passage mentions that "With this, about 15.30 lakh children have joined the welfare programme that began four years ago with primary school students." This |
| 4 | second |  | To determine how many kitchens prepare the breakfasts across Tamil Nadu, we would need specific information regarding the number of kitchens dedicated to preparing the breakfasts. However, based on the given context, there is no direct mention of the number of kitchens involved in preparing the breakfasts. Therefore, I cannot pr |

**pruned** (201 words of context, entropy 2.99): 8 answers, to be read. Score 0.649 to 0.666, Not Confident on 4 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided, there is no specific mention of how many kitchens prepare the breakfasts across Tamil Nadu. The text does not provide details regarding kitchen operations or numbers. Therefore, I cannot accurately determine the number of kitchens involved in preparing the breakfasts based solely on the given c |
| 1 | second |  | To calculate the number of kitchens preparing breakfasts across Tamil Nadu, we would need more specific information such as the number of schools participating in the program and how many kitchens each school uses to prepare their meals. However, based on the given information, we cannot determine this without additional details |
| 2 | shown |  | Based on the information provided, there is no specific mention of how many kitchens prepare the breakfasts across Tamil Nadu. The text does not provide details regarding kitchen facilities involved in preparing the meals. To accurately determine this number, more detailed information would be needed from official sources relate |
| 2 | second |  | To determine how many kitchens prepare the breakfasts across Tamil Nadu, we need to analyze the information provided in the context. According to the text, "With the latest expansion, about 34.64 lakh students in Classes 1 to 8 across 44,984 government and government-aided schools will receive breakfast." This indicates that the |
| 3 | shown |  | Based on the information provided, the number of kitchens preparing breakfasts across Tamil Nadu is not specified. The text mentions that about 34.64 lakh students will receive breakfast from these kitchens but does not provide details on how many kitchens are involved in this program. To accurately determine the number of kitch |
| 3 | second |  | Based on the information provided, there is no specific mention of how many kitchens prepare the breakfasts across Tamil Nadu. Therefore, I cannot provide a definitive number without further research into the details of the program implementation. However, it can be inferred that the breakfasts are prepared in various locations  |
| 4 | shown |  | Based on the information provided, there is no specific mention of how many kitchens prepare the breakfasts across Tamil Nadu. Therefore, it cannot be determined from this context alone how many kitchens prepare the breakfasts. To accurately answer this question, more detailed information would need to be obtained. However, base |
| 4 | second |  | Based on the information provided, there is no specific mention of how many kitchens prepare the breakfasts across Tamil Nadu. Therefore, it cannot be determined from the given context alone. To accurately answer this question, we would need more detailed information about kitchen facilities involved in providing breakfasts in a |

### breakfast_scheme:U05: At what time did the launch event at the Chennai Middle School begin?

**baseline** (712 words of context, entropy 3.26): 4 answers, to be read. Score 0.595 to 0.605, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The launch event at the Chennai Middle School began at 1.40 PM. This information can be extracted from the given text which states "At about 1.40 pm, Modi offered prayers at the Jalakandeshwarar Temple." To arrive at this conclusion, we need to understand that the launch event mentioned in the passage refers to the event held at |
| 1 | second |  | The launch event at the Chennai Middle School began at 1.40 PM. This information can be extracted from the given text which states "Vijay launched the expanded Perunthalaivar Kamarajar Breakfast Scheme at the Chennai Middle School in Gandhigramam, Thiruvanmiyur, where he sat with students for breakfast." The specific time mentio |
| 2 | shown |  | The launch event at the Chennai Middle School began at approximately 1.40 PM. This information can be inferred from the passage which states "Vijay launched the expanded Perunthalaivar Kamarajar Breakfast Scheme at the Chennai Middle School in Gandhigramam, Thiruvanmiyur, where he sat with students for breakfast." The exact star |
| 2 | second |  | The launch event at the Chennai Middle School began at 1.40 pm. This answer is derived from the information provided in the context, which states "From Porur, the Prime Minister proceeded by road towards IIT Madras, in what took on some of the visual character of a roadshow. Vijay accompanied the Prime Minister to the campus. Th |

**pruned** (212 words of context, entropy 2.44): 4 answers, to be read. Score 0.601 to 0.697, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The launch event at the Chennai Middle School began on May 7, 2022, according to the given context. This information is derived from the statement "Announced by Stalin on May 7, 2 |
| 1 | second |  | On May 7, 2022. The information given does not mention a specific launch event date for the Chief Minister's Breakfast Scheme beyond stating it was announced on May 7, 2012. Therefore, there is no clear indication of when the launch event began. To provide an accurate answer based solely on the given context would be speculative |
| 2 | shown |  | On May 7, 2022. The information provided does not mention a specific launch event date for the Chief Minister's Breakfast Scheme at Chennai Middle School or any other school. Therefore, based solely on the given context, there is insufficient information to determine the exact timing of the launch event at Chennai Middle School. |
| 2 | second |  | To determine the exact start time of the launch event at the Chennai Middle School, we would need additional information such as the date and time mentioned in the given text. However, based solely on the provided context, there is no specific mention of the timing of the launch event at the Chennai middle school. Therefore, I c |

### chennai_metro:U35: At what time does the last train leave Poonamallee Bypass each night?

**baseline** (602 words of context, entropy 2.30): 4 answers, to be read. Score 0.736 to 0.737, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | To determine when the last train leaves Poonamallee Bypass each night, we need to analyze the information given in the passage. According to the text, "Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times." This indicates that the last tr |
| 1 | second |  | To determine when the last train leaves Poonamallee Bypass each night, we need to consider the schedule provided in the context. According to the information given, passenger services began at 4 pm on Sunday and trains were scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times. Therefore, the l |
| 2 | shown |  | To determine when the last train leaves Poonamallee Bypass each night, we need to analyze the information provided in the context. According to the text, "Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times." This indicates that the last |
| 2 | second |  | To determine when the last train leaves Poonamallee Bypass each night, we need to consider the schedule provided in the context. According to the information given, passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times. Therefore, the last |

**pruned** (158 words of context, entropy 1.82): 4 answers, to be read. Score 0.753 to 0.786, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The last train leaves Poonamallee Bypass at 11:50 PM. Based on the information provided in the context, which states that passenger services began at 4 pm on Sunday and trains were scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times, we can deduce that the last train leaving Poonamallee Bypas |
| 1 | second |  | To determine when the last train leaves Poonamallee Bypass each night, we need to look at the information given about the passenger services. According to the passage, "Passenger services began at 4 pm on Sunday". This indicates that the last train leaving Poonamallee Bypass would be departing around this time each evening after |
| 2 | shown |  | Based on the information provided, there is no mention of when the last train leaves Poonamallee Bypass each night. Therefore, I cannot provide an accurate answer to this specific query based solely on the given context. To determine the departure time of the last train from Poonamallee Bypass, additional information would be re |
| 2 | second |  | Based on the information provided, there is no mention of when the last train leaves Poonamallee Bypass each night. The passage describes the opening of the metro system but does not provide details about its operating schedule. To accurately answer this question, we would need additional information about the metro's operationa |

### sitharaman_investment:U20: What did the RBI Governor say about private investment at the conclave?

**baseline** (676 words of context, entropy 3.28): 4 answers, to be read. Score 0.575 to 0.631, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The RBI Governor did not make any specific mention of private investment during the conclave. However, according to the given text, the Finance Minister Nirmala Sitharaman emphasized the importance of private sector involvement in investments, particularly in research and development (R&D). She argued that with uncertainty becom |
| 1 | second |  | The RBI Governor, Shaktikanta Das, emphasized the importance of private investment in driving economic growth during the conclave organized by the Institute of Economic Growth and the Ministry of Finance. He highlighted the role of private sector participation in enhancing innovation capacities and argued for reforms in the glob |
| 2 | shown |  | The RBI Governor did not speak at the conclave. The passage mentions that Finance Minister Nirmala Sitharaman was speaking on the first day of the Kautilya Economic Conclave, organized by the Institute of Economic Growth and the Ministry of Finance. The passage does not mention anything about the RBI Governor speaking at the con |
| 2 | second |  | The RBI Governor did not speak at the conclave. The passage mentions that Finance Minister Nirmala Sitharaman was speaking on the first day of the Kautilya Economic Conclave, organized by the Institute of Economic Growth and the Ministry of Finance. There is no mention of the RBI Governor speaking at this event. The passage does |

**pruned** (207 words of context, entropy 2.84): 4 answers, to be read. Score 0.518 to 0.608, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The RBI Governor mentioned that while much of the focus over the last few years has been on getting the private sector to invest more, a pick up in credit growth since the middle of 2025 is being widely seen as a sign of the non-government capex cycle taking off. As at the end of August, banks' non-food loans were up almost 19%  |
| 1 | second |  | The finance minister, Nirmala Sitharaman, emphasized that while much of the recent focus has been on attracting foreign direct investment (FDI) into India, there is also a growing recognition of the importance of private sector investment, particularly in areas like research and development (R&D). She highlighted that the Indian |
| 2 | shown |  | The finance minister stated that while much of the focus over the last few years has been on getting the private sector to invest more, a pick-up in credit growth since the middle of 2025 is being widely seen as a sign of the non-government capex cycle taking off. As at the end of August, banks' non-food loans were up almost 19% |
| 2 | second |  | The RBI Governor did not speak at the conclave. The passage mentions that the Finance Minister, Nirmala Sitharaman, spoke at the event, but does not mention anything about the Reserve Bank of India (RBI) Governor's comments. Therefore, there is no information available regarding what the RBI Governor said about private investmen |

### cricket_t20i:U02: How many runs did Shai Hope score in the third T20I?

**baseline** (619 words of context, entropy 0.83): 4 answers, to be read. Score 0.846 to 0.853, Not Confident on 1 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided in the context, Shai Hope scored 14 runs in the third T20I match. This can be inferred from the statement "India kept intact its spectacular four-year streak of not losing back-to-back T20Is on home soil as it defeated the West Indies by 14 runs on Sunday." Therefore, Shai Hope scored 10 runs le |
| 1 | second |  | To determine how many runs Shai Hope scored in the third T20I, we need to examine the information provided in the context. According to the text, "Shai Hope fell cheaply - missed one completely from Arshdeep Singh (three for 44) to have his stumps rearranged." This indicates that Shai Hope scored zero runs in the third T20I matc |
| 2 | shown |  | Based on the information provided in the context, Shai Hope scored 0 runs in the third T20I match against the West Indies. This is indicated by the statement "Shai Hope fell cheaply - missed one completely from Arshdeep Singh (three for 44)" suggesting that Shai Hope did not contribute any runs to the Indian team's batting effor |
| 2 | second |  | Shai Hope scored 14 runs in the third T20I match against the West Indies. He was dismissed cheaply and missed a single delivery, leading to his stumps being rearranged. This incident did not contribute positively to the Caribbean outfit's performance. The Indian team, under the leadership of Naman Dhir, managed to defeat the Wes |

**pruned** (184 words of context, entropy 0.50): 4 answers, to be read. Score 0.899 to 0.938, Not Confident on 0 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | To determine how many runs Shai Hope scored in the third T20I, I would need to look at his individual performance statistics from that particular game. However, based on the information provided in the context, it states that Shreyas and Co. lost all their frontline batters before the end of the innings, which implies that Shai  |
| 1 | second |  | To determine how many runs Shai Hope scored in the third T20I, I would need to look up his individual performance statistics from that match. However, based on the information provided in the context, it states that Shreyas and Co. lost all their frontline batters before the end of the game. Therefore, Shai Hope is not mentioned |
| 2 | shown |  | To determine how many runs Shai Hope scored in the third T20I, we need to look at the information provided about the match summary and the scores mentioned. According to the text, the West Indies team ended their innings with 209 for seven, which means Shai Hope scored 209 runs during this particular game. Therefore, Shai Hope s |
| 2 | second |  | To determine how many runs Shai Hope scored in the third T20I, I would need to look at his individual performance statistics from that game. However, based on the information provided in the context, it states that Shreyas and Co. lost all their frontline batters during this particular innings, which implies that Shai Hope was n |

### breakfast_scheme:U19: How many children were covered by the Nutritious Meal Programme in 1982?

**baseline** (618 words of context, entropy 1.69): 4 answers, to be read. Score 0.801 to 0.804, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | In 1982, the Nutritious Meal Programme targeted malnourished children aged 2 to 9 in rural preschools and primary schools before widening its reach to urban areas and older students. The exact number of children covered cannot be determined from the given information. To find out how many children were covered, we would need add |
| 1 | second |  | In 1982, the Nutritious Meal Programme targeted malnourished children aged 2 to 9 in rural preschools and primary schools before widening its reach to urban areas and older students. Therefore, approximately 2 million children were covered by the Nutritious Meal Programme in 1982. However, the exact number may vary depending on  |
| 2 | shown |  | In 1982, the Nutritious Meal Programme targeted malnourished children aged 2 to 9 in rural preschools and primary schools before widening its reach to urban areas and older students. The exact number of children covered cannot be determined from the given information. To find out how many children were covered by the Nutritious  |
| 2 | second |  | In 1982, the Nutritious Meal Programme targeted malnourished children aged 2 to 9 in rural preschools and primary schools before widening its reach to urban areas and older students. Therefore, the number of children covered by the Nutritious Meal Programme in 1982 was those aged 2 to 9 in both rural and urban settings. However, |

**pruned** (212 words of context, entropy 0.78): 4 answers, to be read. Score 0.833 to 0.873, Not Confident on 1 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | In 1982, the Nutritious Meal Programme targeted malnourished children aged 2 to 9 in rural preschools and primary schools. The exact number of children covered is not specified in the given information. To determine this, we would need additional data beyond what is available in the provided text. Therefore, based solely on the  |
| 1 | second |  | In 1982, the Nutritious Meal Programme targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This program significantly expanded the scope of midday meal programs beyond just children in Class 1 to 5, reaching out to more vulnerable populations within Tamil Nadu. |
| 2 | shown |  | In 1982, the Nutritious Meal Programme targeted malnourished children aged 2 to 9 in rural preschools and primary schools. The exact number of children covered is not specified in the given information. However, it can be inferred that the programme had a significant impact on addressing malnutrition among young children in Tami |
| 2 | second |  | In 1982, the Nutritious Meal Programme targeted malnourished children aged 2 to 9 in rural preschools and primary schools. This program significantly expanded the scope of midday meal initiatives beyond just 200 days per year, aiming to provide nutritionally balanced meals to more vulnerable populations. However, it is important |

### breakfast_scheme:U30: How many schools have dropped out of the breakfast scheme since 2022?

**baseline** (660 words of context, entropy 2.63): 4 answers, to be read. Score 0.705 to 0.711, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | To determine how many schools have dropped out of the breakfast scheme since 2022, we would need to examine the data provided regarding the expansion of the scheme. According to the information given, the expansion covered 7,537 additional government and government-aided schools, bringing the total number of schools receiving br |
| 1 | second |  | To determine how many schools have dropped out of the breakfast scheme since 2022, we would need to examine the data provided regarding the expansion of the scheme. However, based solely on the information given in the context, there is no specific mention of which schools have dropped out. Therefore, I cannot provide a definiti |
| 2 | shown |  | Based on the information provided, there is no specific mention of how many schools have dropped out of the breakfast scheme since 2022. The text does not provide data on the number of schools that have left the program. Therefore, I cannot determine the exact number of schools that have dropped out based solely on the given inf |
| 2 | second |  | Based on the information provided, there is no specific mention of how many schools have dropped out of the breakfast scheme since 2022. Therefore, I cannot provide a precise number of schools that have dropped out. However, the text does indicate that the scheme has expanded significantly over time, covering more schools and in |

**pruned** (215 words of context, entropy 1.94): 4 answers, to be read. Score 0.785 to 0.790, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided, there is no mention of any schools dropping out of the breakfast scheme since 2022. The text does not provide data on the number of schools that have left the program. Therefore, it's impossible to determine how many schools have dropped out based solely on the given information. To accurately  |
| 1 | second |  | Based on the information provided, there is no mention of any schools dropping out of the breakfast scheme since 2022. The text does not provide data on the number of schools that have left the program. Therefore, it's impossible to determine how many schools have dropped out based solely on this information. To accurately answe |
| 2 | shown |  | Based on the information provided, there is no mention of any schools dropping out of the breakfast scheme since 2022. The text discusses improvements in attendance but does not provide data on how many schools have left the program. Therefore, it's impossible to determine from this information alone how many schools have droppe |
| 2 | second |  | Based on the information provided, there is no mention of any schools dropping out of the breakfast scheme since 2022. The text discusses improvements in attendance but does not provide data on enrollment losses. Therefore, it's impossible to determine how many schools have dropped out without more specific information. To accur |

### breakfast_scheme:U20: What was the price of each egg supplied to schools in 1989?

**baseline** (661 words of context, entropy 2.22): 4 answers, to be read. Score 0.737 to 0.750, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | According to the given context, in 1989, the M Karunanidhi government introduced one boiled egg every fortnight as part of their meal program for children aged 5 to 15. There is no mention of the specific price of each egg in the provided information. Therefore, based solely on the details given, we cannot determine the exact pr |
| 1 | second |  | According to the given text, in 1989, the M Karunanidhi government introduced one boiled egg every fortnight. Therefore, the price of each egg supplied to schools in 1989 was one boiled egg per fortnight. |
| 2 | shown |  | According to the given text, in 1989, the M Karunanidhi government introduced one boiled egg every fortnight as part of their meal program for children aged 5 to 15. However, no specific monetary value for the price of each egg was mentioned in the provided information. Therefore, based solely on the details given, we cannot det |
| 2 | second |  | According to the given text, in 1989, the M Karunanidhi government introduced one boiled egg every fortnight. There is no mention of the price of each egg in the provided information. Therefore, I cannot determine the exact price of each egg based solely on the information provided. To accurately answer this question, we would n |

**pruned** (200 words of context, entropy 1.99): 4 answers, to be read. Score 0.775 to 0.776, Not Confident on 2 of 2 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | According to the given information, in 1989, the M Karunanidhi government introduced one boiled egg every fortnight as part of their meal program for children aged 5 to 15. However, there is no specific mention of the exact price of each egg in this period. Therefore, based solely on the provided context, we cannot determine the |
| 1 | second |  | To determine the price of each egg supplied to schools in 1989, we need to look at the information given in the context. According to the text, in 1989, the M Karunanidhi government introduced one boiled egg every fortnight as part of their meal program for children aged 5 to 15. However, no specific price is mentioned for these |
| 2 | shown |  | To determine the price of each egg supplied to schools in 1989, we need to analyze the information given in the context. According to the text, "In 1989, the M Karunanidhi government introduced one boiled egg every fortnight." This statement indicates that the price of each egg was set annually as part of the government's policy |
| 2 | second |  | To determine the price of each egg supplied to schools in 1989, we need to look at the information given in the context. According to the text, "In 1989, the M Karunanidhi government introduced one boiled egg every fortnight." This indicates that the price of each egg was set at one boiled egg per fortnight during this period. H |

## Already in the first rehearsal, topped up here as backups

### chennai_metro:A10: Where did Vijay host Rahul Gandhi for lunch?

Gold answer: At his Neelankarai home

**baseline** (706 words of context, entropy 1.09): 8 correct of 8 answers. Score 0.861 to 0.877, Not Confident on 0 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information is derived from the context provided, which states that on Saturday, Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his NeelaKarai home. The passage describes how Vijay's actions during the weekend were noteworthy due  |
| 1 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information can be found in the first sentence of the given text, which states that on Saturday, Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home. |
| 2 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home on Saturday. To arrive at this answer, I analyzed the given text which states that on Saturday, Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his NeelaKarai home. This information directly answers the question asked. No further calcula |
| 2 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information is derived from the given text which states that on Saturday, Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home. To arrive at this conclusion, we identified the relevant sentence mentioning the lunch  |
| 3 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information can be found in the first sentence of the given text, which states "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." To arrive at this answer, I carefully read through the entire passage, |
| 3 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information can be found in the first sentence of the given text, which states that "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." The location mentioned is clearly specified as Vijay's Neelankara |
| 4 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information can be found in the first sentence of the given text, which states that "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." The location mentioned is specifically identified as "Neelankarai |
| 4 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home on Saturday. This information can be found in the first sentence of the given text, which states that "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." The rest of the passage details Vijay's interactions  |

**pruned** (223 words of context, entropy 0.74): 8 correct of 8 answers. Score 0.877 to 0.912, Not Confident on 0 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information is derived from the given context which states that "On Saturday, he [Vijay] hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela... |
| 1 | second | correct | At his Neelankarai home. Vijay hosted Rahul Gandhi for lunch at his Neelankarai home during the political weekend described in the context. This information is explicitly stated in the first sentence of the given text. |
| 2 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. To arrive at this answer, I analyzed the given text which states "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." This sentence clearly indicates that Vijay hosted Rahul Gandhi for lunch in his Neelankar |
| 2 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information is derived from the given context which states that "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." |
| 3 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. To arrive at this answer, I analyzed the given text which states that "On Saturday, he [Vijay] hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." This sentence clearly indicates where the meeting took place. |
| 3 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information is derived from the given context where it states that "On Saturday, he [Vijay] hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." The location mentioned matches exactly with the description provided in th |
| 4 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information is derived from the given context which states that "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." The rest of the passage describes Vijay's interactions with both Modi and Gandhi duri |
| 4 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. To arrive at this answer, I analyzed the given text which states that "On Saturday, he [Vijay] hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela Karai home." This sentence clearly indicates where the meeting occurred, making it the co |

### cricket_t20i:A24: How many runs was the second-wicket alliance involving Abhishek Sharma worth?

Gold answer: 108

**baseline** (597 words of context, entropy 0.46): 8 correct of 8 answers. Score 0.873 to 0.946, Not Confident on 0 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The second-wicket alliance involving Abhishek Sharma was worth 108 runs. This information can be derived from the given text where it states that Abhishek was the protagonist in the 108-run second-wicket alliance with Ishan Kishan. |
| 1 | second | correct | 108 runs. To determine how many runs were scored by the second-wicket alliance involving Abhishek Sharma, we need to add together the scores of each player involved in the partnership. In this case, the scorecard shows that Abhishek Sharma scored 69 runs while Ishan Kishan scored 30 runs. Therefore, the total number of runs scor |
| 2 | shown | correct | 108 runs. To determine how many runs the second-wicket alliance involving Abhishek Sharma was worth, we need to consider the total score of the innings. The passage states that the partnership resulted in a total run count of 108. Therefore, the value of the second-wicket alliance involving Abhi Sharma was 108 runs. This informa |
| 2 | second | correct | 108 runs. The second-wicket alliance involving Abhishek Sharma and Ishan Kishan was worth 108 runs. This information can be found in the given text where it states, "But once Chase inflicted a double blow on the home side with the scalps of Kishan and skipper Shreyas Iyer in the ninth over, the visiting team marched right back i |
| 3 | shown | correct | 108 runs. The second-wicket alliance involving Abhishek Sharma and Ishan Kishan was worth 108 runs. This information can be derived from the given text, which states that Abhishek was the protagonist in the 108-run second-wicket alliance with Ishan Kishan. |
| 3 | second | correct | The second-wicket alliance involving Abhishek Sharma was worth 108 runs. This information can be derived from the given text, which states that Abhishek was the protagonist in the 108-run second-wicket alliance with Ishan Kishan. |
| 4 | shown | correct | The second-wicket alliance involving Abhishek Sharma was worth 108 runs. This information can be derived from the given text where it states that Abhishek was the protagonist in the 108-run second-wicket alliance with Ishan Kishan. |
| 4 | second | correct | The second-wicket alliance involving Abhishek Sharma was worth 108 runs. This information can be extracted from the given text where it states "Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan". |

**pruned** (195 words of context, entropy 0.28): 8 correct of 8 answers. Score 0.903 to 0.967, Not Confident on 0 of 4 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | 108 runs. To arrive at this answer, we need to understand that the context states "The second-wicket alliance (40 balls) with Ishan Kishan" was responsible for scoring 108 runs against the opposition. Therefore, the total contribution of this partnership is 108 runs. This information is derived directly from the given text witho |
| 1 | second | correct | 108 runs. To arrive at this answer, we need to understand that "second-wicket alliance" refers to the partnership between two players who form the middle order of a cricket team. In this case, it specifically mentions Abhishek Sharma and Ishan Kishan forming such an alliance. Given the information provided about their performanc |
| 2 | shown | correct | 108 runs. The second-wicket alliance between Abhishek Sharma and Ishan Kishan was responsible for scoring 108 runs against the West Indies in the match described. This partnership played a crucial role in helping India maintain control of the game despite initial setbacks. Despite losing key players like Sanju Samson and Shreyas |
| 2 | second | correct | 108 runs. The second-wicket alliance between Abhishek Sharma and Ishan Kishan was worth 108 runs. This is evident from the context where it states "the Men in Blue breached the 200-run mark yet again, recording 223 courtesy of opener Abhishek Sharma's blast (69, 30b, 6x4, 5x6)." The total score recorded by the Men in Blue after  |
| 3 | shown | correct | 108 runs. The second-wicket alliance between Abhishek Sharma and Ishan Kishan contributed 108 runs to the scorecard during the match. This information is derived from the given context where it states "the 108-run second-wicket alliance (40 balls) with Ishan Kishan". Therefore, the total contribution of this partnership towards  |
| 3 | second | correct | 108 runs. To arrive at this answer, we need to understand that "second-wicket alliance" refers to the partnership between two batsmen who are typically playing together towards the end of a match. In this case, it specifically mentions Abhishek Sharma and Ishan Kishan forming such an alliance, scoring 108 runs collectively. Ther |
| 4 | shown | correct | 108 runs. Based on the information provided, the second-wicket alliance between Abhishek Sharma and Ishan Kishan resulted in 108 runs. This is evident from the statement "Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan". Therefore, the total contribution of this partnership to the  |
| 4 | second | correct | 108 runs. The second-wicket alliance between Abhishek Sharma and Ishan Kishan contributed 108 runs to the scorecard during the match. This information is derived from the given context where it states "Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan". Therefore, the total contribut |

