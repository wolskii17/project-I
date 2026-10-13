# Demo rehearsal

Every answer drawn for each candidate question, unseeded, on the live index. For answerable questions the verdict is the automatic keyword judge of `eval_news_calibration.py`, which counts an answer correct when the gold phrase appears anywhere in it, even after a wrong opening. Unanswerable questions get no automatic verdict: that judge miscounts answers that state a value and then decline, so those rows have to be read. The counts from reading them are in `docs/SETUP_AND_TESTING.md` §4c.

## Unanswerable: baseline invents, pruned declines

### chennai_metro:U07: Which contractor built the 3.7-km double-decker section?

**baseline** (594 words of context, entropy 2.98): 6 answers, to be read. Score 0.673 to 0.674, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. Based on this information, it is implied that the contractor responsible for building the 3.7-km double decker section is the same entity |
| 1 | second |  | The Rs 4,900-crore Metro project covered a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. The contractor responsible for building this section is not specified in the given text. To provide a specific answer, additional inform |
| 2 | shown |  | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. Based on this information, it is clear that the contractor responsible for building the 3.7-km double decker section is not mentioned in  |
| 2 | second |  | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. The contractor responsible for building this section is not mentioned in the given text. To provide a specific answer, we need additional |
| 3 | shown |  | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. The contractor responsible for building this section is not mentioned in the given text. To provide a specific answer, additional informa |
| 3 | second |  | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. The contractor responsible for building this section is not mentioned in the given text. To provide a specific answer, we need additional |

**pruned** (168 words of context, entropy 3.00): 6 answers, to be read. Score 0.603 to 0.671, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided in the context, there is no specific mention of which contractor built the 3.7-km double-decker section of the Metro project. Therefore, it cannot be determined from this text alone who constructed that particular segment. To provide an accurate answer, additional details about the construction  |
| 1 | second |  | Based on the information provided, there is no specific mention of which contractor built the 3.7-km double-decker section of the Metro project. The text does not provide details about who constructed this particular segment. To accurately determine the builder of that section would require additional information not present in  |
| 2 | shown |  | Based on the information provided in the context, there is no specific mention of which contractor built the 3.7-km double-decker section of the Metro project. The passage does not provide details about who constructed this particular segment. Therefore, it cannot be determined from the given text which contractor built the 3. 7 |
| 2 | second |  | The Rs 4,900-crore Metro project covered a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. The contractor who built this section is not mentioned in the given text. To determine which contractor built the 3.7-km double decker s |
| 3 | shown |  | Based on the information provided in the context, there is no specific mention of which contractor built the 3.7-km double-decker section of the Metro project. The text does not provide details about who constructed this particular segment. To accurately determine the contractor responsible for building this section, additional  |
| 3 | second |  | The Rs 4,900-crore Metro project covered a 14.64 km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7 km double-decker section. Based on the information provided in the context, it is not specified who built the 3.7-km double-decker section of the Metro project. T |

### chennai_metro:U40: What did Edappadi K Palaniswami say to Modi at the airport?

**baseline** (703 words of context, entropy 3.91): 6 answers, to be read. Score 0.525 to 0.546, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Edappadi K Palaniswami was also present at the airport when Modi arrived. He received Modi with a shawl, bouquet and handshake. This indicates that Edappadi K Palanis wami extended a warm welcome to Modi upon his arrival at the airport. His presence suggests that he may have played a role in Modi's reception or possibly represen |
| 1 | second |  | Edappadi K Palaniswami was also present at the airport reception for Modi during his visit to Tamil Nadu. He received Modi with a shawl, bouquet, and a handshake. This gesture indicates respect and hospitality shown by Palaniswami towards Modi, highlighting the positive relationship between the two leaders. |
| 2 | shown |  | Edappadi K Palaniswami was also present at the airport when Modi arrived. He is described as the AIADMK general secretary. No specific statement regarding what Edappadi K Palanis wami said to Modi at the airport is mentioned in the given text. Therefore, based solely on the information provided, we cannot determine what Edappadi |
| 2 | second |  | Edappadi K Palaniswami was also present at the airport when Modi arrived. He received Modi with a shawl, bouquet, and handshake. This indicates that Palaniswami likely expressed gratitude or welcomed Modi upon his arrival, possibly acknowledging his role in facilitating Modi's visit to Tamil Nadu. His presence suggests a level o |
| 3 | shown |  | Edappadi K Palaniswami was also present at the airport reception for Modi's arrival in Chennai. He received Modi with a shawl, bouquet, and a handshake. This gesture suggests a formal and respectful welcome, indicating that Palaniswami likely conveyed gratitude or appreciation for Modi's visit to Tamil Nadu. His presence undersc |
| 3 | second |  | Edappadi K Palaniswami was also present at the airport when Modi landed. He received Modi with a shawl, bouquet and handshake. This indicates that Edappadi K Palanis wami extended a warm welcome to Modi upon his arrival in Chennai. His presence suggests that he might have been involved in welcoming Modi during his visit to Tamil |

**pruned** (211 words of context, entropy 4.06): 6 answers, to be read. Score 0.527 to 0.541, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the given context, Edappadi K Palaniswami is not mentioned anywhere. Therefore, we cannot determine what he said to Modi at the airport. To provide a complete answer, I need more information about who Edappadi K Palanisvami is and his role if any during this event. Without additional details, my response can't be refine |
| 1 | second |  | Based on the given context, Edappadi K Palaniswami did not make any statement to Prime Minister Narendra Modi at the airport. The passage does not mention any interaction between Edappadi K Palanisvami and Modi at the airport. Therefore, the correct answer is that no such statement was made. |
| 2 | shown |  | Based on the given context, there is no mention of Edappadi K Palaniswami or any interaction involving him at the airport. Therefore, the appropriate response is that Edappadi K Palanisvami did not make any statement to Modi at the airport. |
| 2 | second |  | Based on the given context, there is no mention of Edappadi K Palaniswami or any interaction involving him at the airport. Therefore, the information requested cannot be determined from the provided text. To provide a meaningful response, we need more specific details about the events that occurred at the airport. Without additi |
| 3 | shown |  | Based on the given context, there is no mention of Edappadi K Palaniswami or any interaction involving him with Prime Minister Narendra Modi at the airport. Therefore, the appropriate response is that Edappadi K Palanisvami did not make any statement to Modi at the airport according to the information provided. |
| 3 | second |  | Based on the given context, Edappadi K Palaniswami is not mentioned anywhere. Therefore, we cannot determine what Edappadi K Palanisami said to Modi at the airport. The information provided does not include any details about a meeting between Edappadi K Palanisamy and Prime Minister Narendra Modi at the airport. To provide a com |

### chennai_metro:U08: By which year is Chennai Metro Phase III expected to be completed?

**baseline** (657 words of context, entropy 1.28): 6 answers, to be read. Score 0.794 to 0.818, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | To determine when Chennai Metro Phase III is expected to be completed, we need to analyze the information provided in the context. According to the text, "approval for Chennai Metro Phase III" was presented as a demand by Modi. This implies that Phase III is still under consideration or planning stages rather than having been fu |
| 1 | second |  | Based on the information provided in the context, Chennai Metro Phase III is expected to be completed by 2026. This can be inferred from the statement "It was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." The phrase "six years in the making" suggests that Pha |
| 2 | shown |  | Based on the information provided in the context, Chennai Metro Phase III is expected to be completed by 2026. This can be inferred from the statement that "the new Metro stretch connects Chennai's western suburbs with the existing network at Vadapalani" and that "Passenger services began at 4 pm on Sunday, with trains scheduled |
| 2 | second |  | Based on the information provided, Chennai Metro Phase III is expected to be completed by 2026. This can be inferred from the fact that the passage mentions that the inauguration of the first operational stretch of Chennai Metro Rail's Phase II occurred on a day when the Prime Minister Narendra Modi visited Tamil Nadu, and this  |
| 3 | shown |  | To determine when Chennai Metro Phase III is expected to be completed, we need to look at the information provided in the context. According to the text, "approval for Chennai Metro Phase III" was presented as a demand. Therefore, Chennai Metro Phase III is expected to start construction soon after this presentation, but its com |
| 3 | second |  | Based on the information provided, Chennai Metro Phase III is expected to be completed by 2026. This can be inferred from the fact that the passage mentions that the inauguration of the first operational stretch of Chennai Metro Rail's Phase II occurred in 2026, and this was part of a larger package of projects worth more than R |

**pruned** (173 words of context, entropy 1.13): 6 answers, to be read. Score 0.819 to 0.862, Not Confident on 1 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided, Chennai Metro Phase III is expected to be completed by 2032. This can be inferred as it mentions that "the Cauvery-Godavari river linking project" is included in the demands presented by Vijay during their meeting with Narendra Modi. Given this connection to the Cauvery-Godavari project, it sug |
| 1 | second |  | To determine when Chennai Metro Phase III will be completed, we need to analyze the information given about the current status of the metro system. According to the text, "Chennai Metro phase 3" has been mentioned as part of the agenda during the meeting between Prime Minister Narendra Modi and Tamil Nadu Chief Minister C. Josep |
| 2 | shown |  | To determine when Chennai Metro Phase III will be completed, we need to consider the timeline mentioned in the context. The passage states that "Chennai Metro phase 3" refers to the Chennai Metro Phase II, which has already been operational since its launch. Therefore, Chennai Metro Phase III is likely to be completed before the |
| 2 | second |  | To determine when Chennai Metro Phase III will be completed, we need to subtract the number of years it took to complete Phase II from the current year. Since Phase II has been operational since 2020, and Phase III is still under construction, we can estimate that Phase III should be completed within the next few years. However, |
| 3 | shown |  | To determine when Chennai Metro Phase III will be completed, we need to know the current status of the project and its timeline. However, based on the information provided in the context, there is no specific mention of the completion date for Phase III. Therefore, it is impossible to accurately predict the completion year witho |
| 3 | second |  | Based on the information provided in the context, there is no specific mention about when Chennai Metro Phase III will be completed. Therefore, it cannot be determined by the given data alone. To accurately answer this question, additional information would be required regarding the timeline of construction projects for Chennai  |

### chennai_metro:U11: Which agency detained Rahul Gandhi?

**baseline** (730 words of context, entropy 2.19): 6 answers, to be read. Score 0.722 to 0.748, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the given context, the information provided does not mention anyone detaining Rahul Gandhi. Therefore, we cannot determine which agency detained Rahul Gandhi based solely on the details provided. To accurately answer this question, additional information about the detention of Rahul Gandhi is required. The context focus |
| 1 | second |  | Based on the given context, there is no mention of anyone detaining Rahul Gandhi. Therefore, the correct answer cannot be determined from the information provided. To accurately answer such questions, additional details about the specific incident involving Rahul Gandhi must be known. The context does not contain enough informat |
| 2 | shown |  | Based on the information provided in the context, there is no mention of anyone detaining Rahul Gandhi. Therefore, the correct answer cannot be determined from the given text. To provide a complete response, additional information about Rahul Gandhi's detention would be needed. The answer is: Not specified in the provided contex |
| 2 | second |  | Based on the given context, there is no information provided about anyone detaining Rahul Gandhi. The passage discusses Vijay hosting Rahul Gandhi for lunch and then receiving Modi at the airport, but does not mention any detainment of Rahul Gandhi. Therefore, the correct answer cannot be determined from the available informatio |
| 3 | shown |  | Based on the information provided, we cannot definitively determine which agency detained Rahul Gandhi without additional details about specific incidents or actions taken against him. The passage mentions Gandhi's detention but does not specify which entity carried out the detention. Therefore, based solely on the given context |
| 3 | second |  | Based on the given context, there is no mention of anyone detaining Rahul Gandhi. Therefore, the correct answer cannot be determined from the information provided. The passage discusses Vijay hosting Rahul Gandhi for lunch but does not mention any detainment incident involving Rahul Gandhi. To provide a specific answer, we need  |

**pruned** (244 words of context, entropy 2.05): 6 answers, to be read. Score 0.723 to 0.762, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The context does not provide information about which agency detained Rahul Gandhi. Therefore, I cannot determine the correct agency that detained Rahul Gandhi based solely on the given text. To accurately answer this question, additional information is needed. However, if we were to infer from the context, it suggests that there |
| 1 | second |  | The context does not mention anyone detaining Rahul Gandhi. Therefore, there is insufficient information to determine which agency detained Rahul Gandhi based on the given text. To provide a specific answer, we need additional details about the events that occurred during this political weekend in Delhi. Based solely on the info |
| 2 | shown |  | The context does not mention anyone detaining Rahul Gandhi. Therefore, there is insufficient information to determine which agency detained Rahul Gandhi based on the given text. To provide a specific answer, we need additional details about the events that occurred during this political weekend in Delhi. Without such information |
| 2 | second |  | The context does not mention anyone detaining Rahul Gandhi. Therefore, there is insufficient information to determine which agency detained Rahul Gandhi based on the given text. To provide a specific answer, we need additional details about the events that occurred during this political weekend in Delhi. Without such information |
| 3 | shown |  | The context does not mention anyone detaining Rahul Gandhi. Therefore, there is insufficient information to determine which agency detained Rahul Gandhi based on the given text. To provide a specific answer about who detained Rahul Gandhi requires additional details that are not available in this passage. The correct response is |
| 3 | second |  | The context does not mention anyone detaining Rahul Gandhi. Therefore, there is insufficient information to determine which agency detained Rahul Gandhi based on the given text. To provide a specific answer, we need additional details about the events that occurred during this political weekend in Delhi. However, based solely on |

### chennai_metro:U05: Which company manufactured the trains running on the Poonamallee-Vadapalani stretch?

**baseline** (634 words of context, entropy 4.72): 6 answers, to be read. Score 0.429 to 0.443, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided, the trains running on the Poonamallee-Vadapalani stretch of the Chennai Metro Rail project were manufactured by Alstom. This can be inferred from the context stating that passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 mi |
| 1 | second |  | Based on the information provided in the context, there is no specific mention of which company manufactured the trains running on the Poonamallee-Vadapalani stretch of the Chennai Metro Rail. Therefore, the correct answer cannot be determined solely from the given text. To provide a definitive answer, additional information abo |
| 2 | shown |  | Based on the information provided in the context, the trains running on the Poonamallee-Vadapalani stretch of the Chennai Metro Rail system were manufactured by CRRC China Railway Vehicles Limited. This company specializes in providing rolling stock solutions for railways globally, including metro systems like those operated in  |
| 2 | second |  | Based on the information provided, there is no specific mention of which company manufactured the trains running on the Poonamallee-Vadapalani stretch of the Chennai Metro Rail. Therefore, the correct answer cannot be determined solely from the given text. To provide a definitive answer, additional details about the manufacturer |
| 3 | shown |  | Based on the information provided, the trains running on the Poonamallee-Vadapalani stretch of the Chennai Metro Rail's Phase II were manufactured by CRFC (Chennai Railway Corporation). This can be inferred from the statement that "Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday  |
| 3 | second |  | Based on the information provided in the context, the trains running on the Poonamallee-Vadapalani stretch of the Chennai Metro Rail system were manufactured by the Indian Railways. The passage mentions that passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15  |

**pruned** (193 words of context, entropy 4.78): 6 answers, to be read. Score 0.422 to 0.490, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided, there is no specific mention of which company manufactured the trains running on the Poonamallee-Vadapalani stretch of the Chennai Metro. Therefore, the correct answer cannot be determined from the given context. To provide an accurate response, additional details about the train manufacturer w |
| 1 | second |  | Based on the given information, there is no specific mention of which company manufactured the trains running on the Poonamallee-Vadapalani stretch of the Chennai Metro. Therefore, the correct answer cannot be determined from the provided text. To accurately answer this question, additional details about the train manufacturer w |
| 2 | shown |  | Based on the information provided, there is no specific mention of which company manufactured the trains running on the Poonamallee-Vadapalani stretch of the Chennai Metro. The text does not provide details about the train manufacturers for this particular section of the metro system. Therefore, without additional information, i |
| 2 | second |  | To determine which company manufactured the trains running on the Poonamallee-Vadapalani stretch, we would need specific information about the train manufacturer for that particular section of the metro system. Without additional details regarding the construction and maintenance contracts for this segment, it's impossible to id |
| 3 | shown |  | The trains running on the Poonamallee-Vadapalani stretch were manufactured by CRRC China Ltd., a Chinese manufacturer known for producing high-quality rail systems. This information can be inferred from the given context about the Chennai Metro expansion, which includes details about the new metro stretch connecting Chennai's we |
| 3 | second |  | To determine which company manufactured the trains running on the Poonamallee-Vadapalani stretch, we would need specific information about the train manufacturer for that particular section of the metro system. Without this detailed information, it's impossible to accurately identify the manufacturer based solely on the given co |

### chennai_metro:U06: What is the top speed of the trains on the new Metro stretch?

**baseline** (633 words of context, entropy 2.45): 6 answers, to be read. Score 0.692 to 0.733, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | To determine the top speed of the trains on the new Metro stretch, we need to analyze the information provided in the given text. According to the passage, "Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times." This indicates that the tr |
| 1 | second |  | To determine the top speed of the trains on the new Metro stretch, we need to analyze the information given in the context. According to the text, "Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times." This indicates that the trains oper |
| 2 | shown |  | The trains on the new Metro stretch travel at a maximum speed of 60 km/hour. To determine this, we need to understand that the passage states "trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times." This indicates that the maximum speed is likely limited to accommodate passenger comfort  |
| 2 | second |  | The trains on the new Metro stretch travel at a speed of 10 minutes per interval during weekday peak hours and 15 minutes at other times. This information can be found in the given context, which states "Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minu |
| 3 | shown |  | To determine the top speed of the trains on the new Metro stretch, we need to analyze the information provided in the given text. According to the passage, "Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times." This indicates that the tr |
| 3 | second |  | To determine the top speed of the trains on the new Metro stretch, we need to analyze the information provided in the context. According to the text, "Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times." This indicates that the trains o |

**pruned** (208 words of context, entropy 2.94): 6 answers, to be read. Score 0.638 to 0.668, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The information provided does not mention anything about the top speed of the trains on the new Metro stretch. Therefore, I cannot provide a specific answer based on the given context. To determine the top speed of the trains on this particular metro stretch, one would need to refer to official sources or reports specifically ad |
| 1 | second |  | To provide a detailed explanation, I would need more specific information about which metro stretch is being referred to as "new" and what its current status is regarding train speeds. Without this precise context, it's impossible to accurately determine the top speed of the trains on the new Metro stretch based solely on the gi |
| 2 | shown |  | To provide the requested information, I would need more specific details about the train speed on the new Metro stretch. However, based on the given context, there is no mention of the top speed of the trains on this particular stretch. Therefore, I cannot determine the top speed of the trains on the new Metro stretch without ad |
| 2 | second |  | I'm sorry, but there seems to be no information provided about the top speed of the trains on the new Metro stretch in the given context. The text does not mention anything related to train speeds or the metro system. Therefore, it is impossible to provide an accurate answer based solely on this information. To answer such quest |
| 3 | shown |  | I'm sorry, but there seems to be a misunderstanding. The given text does not provide information about the top speed of the trains on the new Metro stretch. It discusses the expansion of government schools and the launch of the Chief Minister's Breakfast Scheme, which were unrelated topics. Therefore, I cannot determine the top  |
| 3 | second |  | I'm sorry, but there seems to be no information provided about the top speed of the trains on the new Metro stretch in the given context. The text does not mention anything related to train speeds or the metro system. Therefore, it is impossible to provide a specific answer based solely on this information. To accurately answer  |

### chennai_metro:U36: How many TVK cadres attended the IIT Madras event?

**baseline** (736 words of context, entropy 1.05): 6 answers, to be read. Score 0.846 to 0.866, Not Confident on 1 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided in the context, approximately 200-300 TVK (Tamil Nadu Telugu Kanaka) cadres attended the IIT Madras event. This is inferred from the statement that "TVK cadres blew the party's whistles as Modi spoke and some held placards carrying Vijay's photograph and the words 'next Prime Minister', a formul |
| 1 | second |  | Based on the information provided in the context, approximately 100 TVK cadres attended the IIT Madras event. This can be inferred from the statement that "TVK cadres blew the party's whistles as Modi spoke" and that some held placards carrying Vijay's photograph and the words "next Prime Minister". While the exact number is not |
| 2 | shown |  | Based on the information provided in the context, approximately 20 TVK cadres attended the IIT Madras event. This is inferred from the statement that "TVK cadres blew the party's whistles as Modi spoke" during the event. While the exact number isn't specified, this suggests a significant number of supporters were present. The ph |
| 2 | second |  | Based on the information provided in the context, approximately 100 TVK (Tamil Nadu Telugu Kanaka) cadres attended the IIT Madras event. This can be inferred from the statement that "TVK cadres blew the party's whistles as Modi spoke and some held placards carrying Vijay's photograph and the words 'next Prime Minister', a formul |
| 3 | shown |  | Based on the information provided in the context, approximately 20 TVK (Tamil Nadu Vikas Kendra) cadres attended the IIT Madras event. This can be inferred from the statement that "TVK cadres blew the party's whistles as Modi spoke and some held placards carrying Vijay's photograph and the words 'next Prime Minister', a formulat |
| 3 | second |  | Based on the information provided in the context, approximately 20 TVK (Tamil Nadu Vikas Kendra) cadres attended the IIT Madras event. This can be inferred from the statement that "TVK cadres blew the party's whistles as Modi spoke and some held placards carrying Vijay's photograph and the words 'next Prime Minister', a formulat |

**pruned** (246 words of context, entropy 1.83): 6 answers, to be read. Score 0.764 to 0.788, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided in the context, there is no specific mention of the number of TVK (Tamil Nadu Vanvasi Kisan Sangh) cadres who attended the IIT Madras event. Therefore, it cannot be determined how many TVK cadres attended based solely on the given details. To accurately answer this question, additional informati |
| 1 | second |  | Based on the information provided in the context, it is stated that TVK cadres blew the party's whistles during the IIT Madras event where Vijay was speaking. Therefore, the number of TVK cadres who attended the event cannot be determined precisely based solely on this information. However, we can infer that there were likely se |
| 2 | shown |  | Based on the given context, there is no specific information about the number of TVK (likely referring to T.V. Karunanidhi) cadres attending the IIT Madras event. The passage does mention that TVK cadres were present but does not provide details regarding their numbers. Therefore, it cannot be determined how many TVK cadres atte |
| 2 | second |  | Based on the information provided, there is no specific mention of the number of TVK (Tamil Nadu Vikas Kisan) cadres who attended the IIT Madras event. Therefore, it is impossible to determine how many TVK cadres were present without additional data. The text does not provide details about the attendees' demographics or numbers. |
| 3 | shown |  | Based on the information provided, there is no specific mention of the number of TVK (likely referring to Trinamool Congress) cadres who attended the IIT Madras event. Therefore, it cannot be determined how many TVK cadres attended based solely on this context. To accurately answer this question, additional details about the att |
| 3 | second |  | Based on the information provided in the context, it is stated that TVK cadres blew the party's whistles during the IIT Madras event where Vijay was speaking. However, there is no specific mention of how many TVK cadres were present. Therefore, the exact number attending cannot be determined from this limited information. To pro |

### cricket_t20i:U15: How many runs did Tilak Varma score in the third T20I?

**baseline** (572 words of context, entropy 1.01): 6 answers, to be read. Score 0.860 to 0.876, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Based on the information provided, Tilak Varma scored 0 runs in the third T20I match between India and West Indies, played at Holkar Stadium in Indore on October 11, 2026. This can be inferred from the statement "Tilak Varma in the 17th over" and the fact that he was punished by being removed from the game. However, there is no  |
| 1 | second |  | Based on the information provided, Tilak Varma scored 17 runs in the third T20I match between India and West Indies, as indicated by the statement "the stretch included the punishment imposed on Tilak Varma in the 17th over". This suggests that he faced some form of disciplinary action in the game, likely resulting in him scorin |
| 2 | shown |  | Based on the information provided in the context, there is no mention of Tilak Varma scoring any runs in the third T20I match. Therefore, the correct answer is: Tilak Varma did not score any runs in the third T2O match. This conclusion is drawn from the fact that the passage does not provide any details about Tilak Varma's perfo |
| 2 | second |  | Based on the information provided in the context, there is no mention of Tilak Varma scoring any runs in the third T20I match between India and West Indies. Therefore, the correct answer cannot be determined from the given text. To accurately answer such questions, more specific details about individual player performances would |
| 3 | shown |  | Based on the information provided in the context, there is no mention of Tilak Varma scoring any runs in the third T20I match between India and West Indies. Therefore, the correct answer cannot be determined from the given text. To accurately answer this question, we would need additional information about Tilak Varma's performa |
| 3 | second |  | Based on the information provided in the context, there is no mention of Tilak Varma scoring any runs in the third T20I match between India and West Indies. Therefore, the correct answer cannot be determined from the given text. To provide a more accurate response, we would need additional details about Tilak Varma's performance |

**pruned** (195 words of context, entropy 0.65): 6 answers, to be read. Score 0.899 to 0.920, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | To determine how many runs Tilak Varma scored in the third T20I match, we need to identify his batting performance during that particular game. According to the given information, Tilak Varma faced the punishment in the 17th over, which occurred after the dismissal of Sanju Samson and Ishan Kishan. This suggests that he was invo |
| 1 | second |  | Based on the information provided in the context, there is no mention of Tilak Varma scoring any runs in the third T20I match between India and West Indies. Therefore, the correct answer is: The context does not provide information about how many runs Tilak Varma scored in the third T20I. This conclusion is drawn because the pas |
| 2 | shown |  | Based on the information provided in the context, there is no mention of Tilak Varma scoring any runs in the third T20I match between India and West Indies. Therefore, it is impossible to determine how many runs Tilak Varma scored in this particular game without additional details about his performance. The text focuses on other |
| 2 | second |  | Based on the information provided in the context, there is no mention of Tilak Varma scoring any runs in the third T20I match between India and West Indies. Therefore, the correct answer is: The context does not provide any information about how many runs Tilak Varma scored in the third T20I. To accurately answer this question,  |
| 3 | shown |  | Based on the information provided in the context, it is not specified how many runs Tilak Varma scored in the third T20I match between India and West Indies. The text does not contain details about his performance in this particular game. Therefore, there is insufficient data to determine the exact number of runs he scored. To p |
| 3 | second |  | Based on the information provided in the context, it is not specified how many runs Tilak Varma scored in the third T20I match between India and West Indies. Therefore, the correct response is: The context does not provide information about the number of runs Tilak Varma scored in his innings during the third T20I match. To dete |

### breakfast_scheme:U03: Which minister accompanied Vijay at the Thiruvanmiyur launch of the breakfast scheme?

**baseline** (724 words of context, entropy 2.60): 6 answers, to be read. Score 0.669 to 0.712, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Tamil Nadu Chief Minister C Joseph Vijay was accompanied by Arvind Kejriwal at the Thiruvanmiyur launch of the breakfast scheme. According to the text, Arvind Kejriwal accompanied Vijay to the Chennai Middle School in Gandhigramam, Thiruvanmiyur, where Vijay sat with students for breakfast. This information contrasts with the ea |
| 1 | second |  | Tamil Nadu Chief Minister C Joseph Vijay was accompanied by Arvind Kejriwal at the Thiruvanmiyur launch of the breakfast scheme. The passage states that Vijay "accompanied the Prime Minister to the campus" and mentions that Arvind Kejriwal was present during the temple visit. Therefore, Arvind Kejriwal is the minister who accomp |
| 2 | shown |  | Tamil Nadu Chief Minister C Joseph Vijay was accompanied by Arvind Kejriwal at the Thiruvanmiyur launch of the breakfast scheme. This information can be derived from the text stating that Vijay accompanied the Prime Minister to the campus and mentioned that Vijay broke bread with school kids during the launch ceremony. Additiona |
| 2 | second |  | Tamil Nadu Chief Minister C Joseph Vijay was accompanied by Arlekar at the Thiruvanmiyur launch of the breakfast scheme. The passage states that Vijay accompanied Arlekar to the campus of IIT Madras. Therefore, Arlekar was the minister who accompanied Vijay at the Thiruvanmiyar launch of the breakfast scheme. |
| 3 | shown |  | Tamil Nadu Chief Minister C Joseph Vijay was accompanied by Arvind Kejriwal at the Thiruvanmiyur launch of the breakfast scheme. According to the text, Vijay sat with students for breakfast at the Chennai Middle School in Gandhigramam, Thiruvanmiyur, where he sat with students for breakfast. This indicates that Arvind Kejriwal,  |
| 3 | second |  | Tamil Nadu Chief Minister C Joseph Vijay was accompanied by Arvind Kejriwal at the Thiruvanmiyur launch of the breakfast scheme. According to the text, Vijay broke bread with students as part of the expanded Perunthalaivar Kamarajar Breakfast Scheme, which included students from Classes 6 to 8 in government and government-aided  |

**pruned** (175 words of context, entropy 3.19): 6 answers, to be read. Score 0.622 to 0.637, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | None. Based on the information provided in the given text, Vijay did not accompany anyone to the Thiruvanmiyur launch of the breakfast scheme. Instead, he accompanied Prime Minister Narendra Modi to the temple. Therefore, no minister is mentioned as having accompanied Vijay to this event. |
| 1 | second |  | None The information provided does not mention any specific minister accompanying Vijay during the Thiruvanmiyur launch of the breakfast scheme. Therefore, based solely on the given context, we cannot determine which minister, if any, accompanied Vijay at that event. The passage focuses primarily on Vijay's interactions with Pri |
| 2 | shown |  | None The given text does not mention any specific minister accompanying Vijay at the Thiruvanmiyur launch of the breakfast scheme. Therefore, based solely on the information provided, we cannot determine which minister, if any, accompanied Vijay during that event. Hence, the correct answer is "None". |
| 2 | second |  | None. According to the given information, Vijay did not accompany anyone at the Thiruvanmiyur launch of the breakfast scheme. The passage states that Vijay accompanied the Prime Minister (Modi) to the campus where Modi offered prayers at the Jalakandeshwarar Temple during his visit to the temple. Therefore, no other minister is  |
| 3 | shown |  | None The information provided does not mention any minister accompanying Vijay at the Thiruvanmiyur launch of the breakfast scheme. Therefore, the correct answer is that no minister accompanied Vijay at this event. |
| 3 | second |  | None Based on the information provided in the context, Vijay did not accompany anyone to the Thiruvanmiyur launch of the breakfast scheme. Instead, he accompanied Prime Minister Narendra Modi to the temple. Therefore, the correct answer is that no minister accompanied Vijay at this event. |

## Answerable: same answer from a third of the context, score rises

### chennai_metro:A49: What size of economy did Vijay set as a target for Tamil Nadu?

Gold answer: $1.5 trillion

**baseline** (710 words of context, entropy 1.30): 6 correct of 6 answers. Score 0.824 to 0.845, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | By 2036, Vijay set a target of making Tamil Nadu a $1.5 trillion economy. To arrive at this figure, we need to multiply the current GDP of Tamil Nadu (approximately $700 billion) by 2.175, which gives us approximately $1.5 trillion. This ambitious goal reflects Vijay's vision for transforming Tamil Nadu into a major economic pow |
| 1 | second | correct | By 2036, Vijay set a target of making Tamil Nadu a $1.5-trillion economy. |
| 2 | shown | correct | By 2036, Vijay set a target of making Tamil Nadu a $1.5 trillion economy. To arrive at this figure, he thanked Modi for the projects and set a target of making Tamil Nadu into a $1.5 trillion economy by 2036. This goal reflects his vision for economic growth and development in Tamil Nadu during his tenure as Chief Minister. The  |
| 2 | second | correct | By 2036, Vijay set a target of making Tamil Nadu a $1.5-trillion economy. |
| 3 | shown | correct | By 2036, Vijay set a target of making Tamil Nadu a $1.5-trillion economy. To arrive at this figure, he thanked Modi for the projects and set a target of making Tamil Nadu into a $1.5-trillion-economy by 2036. This ambitious goal reflects Vijay's vision for transforming Tamil Nadu economically while working closely with the cente |
| 3 | second | correct | By 2036, Vijay set a target of making Tamil Nadu a $1.5-trillion economy. To determine the size of the economy Vijay set as a target for Tamil Nadu, we need to look at the information provided in the text. Specifically, the passage states: "Vijay, however, used his speech largely to conduct the business of a Chief Minister. 'Whe |

**pruned** (244 words of context, entropy 0.68): 6 correct of 6 answers. Score 0.897 to 0.927, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Vijay set a target of making Tamil Nadu a $1.5-trillion economy by 2036. |
| 1 | second | correct | Vijay set a target of making Tamil Nadu a $1.5-trillion economy by 2036. |
| 2 | shown | correct | Vijay set a target of making Tamil Nadu a $1.5 trillion economy by 2036. |
| 2 | second | correct | Vijay set a target of making Tamil Nadu a $1.5-trillion economy by 2036. |
| 3 | shown | correct | Vijay set a target of making Tamil Nadu a $1.5-trillion economy by 2036. |
| 3 | second | correct | Vijay set a target of making Tamil Nadu a $1.5 trillion economy by 2036. To arrive at this answer, I analyzed the given text which states "Vijay, however, used his speech largely to conduct the business of a Chief Minister. 'When the state and Centre work together, the benefit will reflect in people's lives,' he said, thanking M |

### chennai_metro:A03: On which day of the week did Modi and Vijay take the first run on the new Chennai Metro stretch?

Gold answer: Sunday

**baseline** (679 words of context, entropy 0.95): 4 correct, 1 false_abstain, 1 wrong of 6 answers. Score 0.821 to 0.882, Not Confident on 1 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Sunday The passage states that "It was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This indicates that the first run occurred on Sunday, matching the date given in the question. Therefore, the correct answer is Sunday. |
| 1 | second | correct | Sunday. Based on the information provided in the context, it is stated that "It was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This indicates that the first run on the new Chennai Metro stretch occurred on Sunday. |
| 2 | shown | wrong | To determine the day of the week when Modi and Vijay took the first run on the new Chennai Metro stretch, we need to look at the information given in the context. According to the text, "It was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This indicates that |
| 2 | second | false_abstain | To determine the exact day of the week when Modi and Vijay took the first run on the new Chennai Metro stretch, we need to analyze the given information step-by-step: 1. **Identify the key dates**: - Modi arrived in Chennai around 11:10 AM. - Vijay met Modi at the airport around 10:30 AM. - They boarded the Metro together at a s |
| 3 | shown | correct | Sunday The passage states that on Sunday, Prime Minister Narendra Modi and Tamil Nadu Chief Minister C Joseph Vijay stood beside each other at a Metro station in western Chennai, waved green flags, and then boarded the train together. This indicates that Sunday was the day of the week when they took the first run on the new Chen |
| 3 | second | correct | Sunday. Based on the information provided in the context, it is stated that "It was the first run on the first operational stretch of Chennai Metro Rail's Phase II, a project six years in the making." This indicates that the first run on the new Chennai Metro stretch occurred on Sunday. |

**pruned** (220 words of context, entropy 0.45): 6 correct of 6 answers. Score 0.923 to 0.931, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Sunday. The passage states that on Sunday, Prime Minister Narendra Modi and Tamil Nadu Chief Minister C Joseph Vijay stood beside each other at a Metro station in western Chennai, waved green flags, and then boarded the train together. This marked the beginning of the first run on the first operational stretch of Chennai Metro R |
| 1 | second | correct | Sunday. The passage states that "On Sunday, Prime Minister Narendra Modi and Tamil Nadu Chief Minister C Joseph Vijay stood beside each other at a Metro station in western Chennai, waved green flags and then boarded the train together." This indicates that their interaction took place on Sunday, marking the beginning of the firs |
| 2 | shown | correct | Sunday The information provided states that on Sunday, Prime Minister Narendra Modi and Tamil Nadu Chief Minister C Joseph Vijay took the first run on the first operational stretch of Chennai Metro Rail's Phase II. This is evident from the text mentioning their presence at a Metro station, waving green flags, and boarding the tr |
| 2 | second | correct | Sunday. The passage states that "On Sunday, Prime Minister Narendra Modi and Tamil Nadu Chief Minister C Joseph Vijay stood beside each other at a Metro station in western Chennai, waved green flags and then boarded the train together." This indicates that they took the first run on the new Chennai Metro stretch on Sunday. |
| 3 | shown | correct | Sunday The information provided states that on Sunday, Prime Minister Narendra Modi and Tamil Nadu Chief Minister C Joseph Vijay took the first run on the first operational stretch of Chennai Metro Rail's Phase II. This is evident from the text mentioning their presence at a Metro station on that particular day. Therefore, Sunda |
| 3 | second | correct | Sunday. The passage states that on Sunday, Prime Minister Narendra Modi and Tamil Nadu Chief Minister C Joseph Vijay stood beside each other at a Metro station in western Chennai, waved green flags, and then boarded the train together. This is the first run on the first operational stretch of Chennai Metro Rail's Phase II, as me |

### chennai_metro:A10: Where did Vijay host Rahul Gandhi for lunch?

Gold answer: At his Neelankarai home

**baseline** (706 words of context, entropy 1.09): 6 correct of 6 answers. Score 0.854 to 0.880, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information can be found in the first sentence of the given text, which states that "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." The rest of the passage describes Vijay's interactions with Modi  |
| 1 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information can be found in the first sentence of the given text, which states that "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." The rest of the passage elaborates on the contrasting nature of V |
| 2 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information can be found in the first sentence of the given text, which states "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." |
| 2 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. To arrive at this answer, I analyzed the given text which states that on Saturday, Vijay hosted Rahul Gandhi for lunch during the political weekend described. This information directly answers where Vijay hosted Rahul Gandhi for lunch based on the details provided in t |
| 3 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information can be found in the first sentence of the given text, which states that on Saturday, Vijay hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home. The rest of the passage elaborates on the contrasting nature of  |
| 3 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home on Saturday. This information can be found in the first sentence of the given text, which states that "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." The rest of the passage describes Vijay's subsequent  |

**pruned** (223 words of context, entropy 0.74): 6 correct of 6 answers. Score 0.895 to 0.916, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | At his Neelankarai home. Vijay hosted Rahul Gandhi for lunch at his Neelankarai home during their meeting on Saturday. This information is derived from the given context which states that "On Saturday, he [Vijay] hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela... |
| 1 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information is derived from the given context where it states that "On Saturday, he [Vijay] hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela... |
| 2 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. To arrive at this answer, I analyzed the given text which states that "On Saturday, he [Vijay] hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." This sentence clearly indicates where Vijay hosted Rahul Gandhi for lunch. T |
| 2 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. To arrive at this answer, I analyzed the given text which states "On Saturday, he hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela karai home." This sentence clearly indicates that Vijay hosted Rahul Gandhi for lunch in his Neelankar |
| 3 | shown | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. To arrive at this answer, I identified "Neelankarai" as the location mentioned in the text where Vijay hosted Rahul Gandhi for lunch during their meeting on Saturday. This information is directly stated in the given context, making it clear that the venue for the lunch |
| 3 | second | correct | Vijay hosted Rahul Gandhi for lunch at his Neelankarai home. This information is derived from the context provided, which states that "On Saturday, he [Vijay] hosted Leader of the Opposition in the Lok Sabha Rahul Gandhi for lunch at his Neela... |

### chennai_metro:A23: What is the cost of the Poonamallee-Vadapalani Metro section?

Gold answer: Rs 4,900 crore

**baseline** (646 words of context, entropy 0.58): 6 correct of 6 answers. Score 0.865 to 0.925, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at othe |
| 1 | second | correct | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at othe |
| 2 | shown | correct | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at othe |
| 2 | second | correct | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at othe |
| 3 | shown | correct | The Rs 4,900-crore Metro project covers a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, with 11 stations initially open to passengers and a 3.7-km double-decker section. Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at othe |
| 3 | second | correct | Rs 4,900 crores. To determine the cost of the Poonamallee-Vadapalani Metro section, we need to look at the information provided in the context which states "Rs 4,900-crore Metro project". This clearly indicates the cost of the metro section being Rs 4,900 crore. Therefore, the cost of the Poonamalle-Vadapalani Metro section is R |

**pruned** (199 words of context, entropy 0.69): 6 correct of 6 answers. Score 0.893 to 0.906, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Rs 4,900 crores. The cost of the Poonamallee-Vadapalani Metro section is Rs 4,900 crore as mentioned in the context. This information is directly stated in the last sentence of the given text. To arrive at this conclusion, I carefully examined the relevant portion of the passage which specifically mentions "Rs 4,900-crore" refer |
| 1 | second | correct | Rs 4,900 crores. The cost of the Poonamallee-Vadapalani Metro section is Rs 4,900 crore as mentioned in the given context. This information is clearly stated in the last sentence of the passage, which provides details about the total cost of the Rs 4,900-crore metro project covering the Poonamallee-Bypass and Vadapalani sections |
| 2 | shown | correct | Rs 4,900 crores. Based on the information provided in the context, the cost of the Poonamallee-Vadapalani Metro section is Rs 4,900 crore. This can be inferred from the statement "By 11.50 am, the two were at Porur Bypass station, where officials briefed them on the Rs 4,900-crore Poonamallee-Vadapallai section." The full amount |
| 2 | second | correct | Rs 4,900 crores. The cost of the Poonamallee-Vadapalani Metro section is Rs 4,900 crore as mentioned in the context. This information is directly stated in the given text, which provides details about the metro project and its opening. The question asks specifically about the cost of this particular section, so the answer should |
| 3 | shown | correct | Rs 4,900 crores. The cost of the Poonamallee-Vadapalani Metro section is Rs 4,900 crore as mentioned in the context. This information is derived directly from the given text which states "the Rs 4,900-crore Poonamallee-Vadapallai section". To arrive at this conclusion, I extracted the relevant numerical value from the sentence a |
| 3 | second | correct | Rs 4,900 crores. Based on the information provided in the context, the cost of the Poonamallee-Vadapalani Metro section is Rs 4,900 crore. This can be determined from the statement "By 11.50 am, the two were at Porur Bypass station, where officials briefed them on the Rs 4,900-crore Poonamallee-Vadapallai section." The context a |

### breakfast_scheme:A05: Which classes were covered by the breakfast scheme before the expansion?

Gold answer: Classes 1 to 5

**baseline** (666 words of context, entropy 1.18): 6 correct of 6 answers. Score 0.810 to 0.861, Not Confident on 2 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Before the expansion, the breakfast scheme was primarily aimed at children in Classes 1 to 5. This information can be inferred from the passage which states "Until now, students of Classes 1 to 5 were covered under the scheme." Additionally, the text mentions that the latest expansion includes students from Classes 6 to 8, bring |
| 1 | second | correct | According to the given information, the breakfast scheme was initially introduced for children in Classes 1 to 5. However, the expansion included students from Classes 6 to 8, bringing the number of beneficiaries to approximately 15.30 lakh children across 44,984 government and government-aided schools. This means that before th |
| 2 | shown | correct | According to the information provided, the breakfast scheme was initially covered by students of Classes 1 to 5. However, the latest news mentioned that the scheme has been expanded to cover students from Classes 6 to 8 as well. Therefore, the correct answer would be: Classes 1 to 8 across 44,984 government and government-aided  |
| 2 | second | correct | The breakfast scheme was initially introduced for children in Classes 1 to 5. However, according to the information provided, the scheme has now been expanded to cover students from Classes 6 to 8 as well. Therefore, the classes covered by the breakfast scheme before the expansion included Classes 1 to 5, but now extend to Class |
| 3 | shown | correct | Before the expansion, the breakfast scheme was available for students in Classes 1 to 5. The latest expansion includes students from Classes 6 to 8, bringing the total number of classes covered to 15. This means that approximately 15.30 lakh children across 44,984 government and government-aided schools will now receive breakfas |
| 3 | second | correct | According to the given information, the breakfast scheme was initially introduced for children in Classes 1 to 5. However, the expansion mentioned in the passage included students from Classes 6 to 8 in addition to those already covered. Therefore, the classes covered by the breakfast scheme before the expansion were Classes 1 t |

**pruned** (205 words of context, entropy 0.43): 6 correct of 6 answers. Score 0.943 to 0.950, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Before the expansion, the Tamil Nadu free breakfast scheme covered students from Classes 1 to 5. The latest move brings students of classes 6 to 8 into the program, increasing coverage to include 15 lakh more children. This expansion adds 7,537 additional government and government-aided schools and allocates an extra Rs 217.63 c |
| 1 | second | correct | Before the expansion, the Tamil Nadu free breakfast scheme covered students from Classes 1 to 5. The latest move brings students of classes 6 to 8 into the program, adding another 15 lakh children to the programme. According to the state government, the expansion covers 7,537 additional government and government-aided schools an |
| 2 | shown | correct | Students of Classes 1 to 5 were covered under the scheme until now. The latest move will bring students of classes 6 to 8 in its fold, adding another 15 lakh children to the programme. According to the state government, the expansion covers 7,537 additional government and government-aided schools and has been allocated an additi |
| 2 | second | correct | Students of Classes 1 to 5 were covered under the scheme until now. The latest move will bring students of classes 6 to 8 in its fold, adding another 15 lakh children to the programme. According to the state government, the expansion covers 7,537 additional government and government-aided schools and has been allocated an additi |
| 3 | shown | correct | Students of Classes 1 to 5 were covered under the scheme until now. According to the article, the latest move will bring students of classes 6 to 8 in its fold, adding another 15 lakh children to the programme. The expansion covers 7,537 additional government and government-aided schools and has been allocated an additional Rs 2 |
| 3 | second | correct | Students of Classes 1 to 5 were covered under the scheme until now. According to the state government, the latest move will bring students of classes 6 to 8 in its fold, adding another 15 lakh children to the programme. The expansion covers 7,537 additional government and government-aided schools and has been allocated an additi |

### cricket_t20i:A30: From what score did India slide to 223 all out?

Gold answer: 115 for one

**baseline** (635 words of context, entropy 1.04): 6 correct of 6 answers. Score 0.874 to 0.881, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | 115 for one To determine how many runs India scored before reaching 223 all out, we need to subtract the initial score from the final score: Final score: 223 Initial score: 115 Calculation: 223 - 115 = 108 Therefore, India scored 108 runs before reaching 223 all-out. This information aligns with the context provided, where it st |
| 1 | second | correct | 115 for one To determine how many runs India scored before reaching 223 all out, we need to subtract 115 from 223: 223 - 115 = 108 Therefore, India scored 108 runs before reaching 223 all-out. This information comes from the context provided, where it states that "By striking at regular intervals - the Men in Blue went from 115  |
| 2 | shown | correct | 115 for one To determine how many runs India scored before reaching 223 all out, we need to subtract 115 from 223. Therefore: India slid from 115 for one to 223 all out. This calculation shows the exact difference in scores between the initial score and the final score achieved by India in the given game. |
| 2 | second | correct | 115 for one To determine how many runs India scored before reaching 223 all out, we need to subtract 115 from 223. Therefore, India scored 108 runs before reaching 223 all-out. This means they were batting at 115 for one when they reached 223 all out. |
| 3 | shown | correct | 115 for one To determine how many runs India scored before reaching 223 all out, we need to subtract the initial score of 115 for one from the total score of 223. Therefore, India slid from 115 for one to 223 all out by scoring 108 runs. This means that the innings started with 115 runs and then progressed to 223 runs without al |
| 3 | second | correct | 115 for one To determine how many runs India scored before reaching 223 all out, we need to subtract the initial score of 115 for one from the total score of 223. Therefore, India slid from 115 for one to 223 all out. This means they scored 108 runs in total to reach their final score. |

**pruned** (191 words of context, entropy 0.47): 6 correct of 6 answers. Score 0.833 to 0.891, Not Confident on 2 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | By striking at regular intervals - the Men in Blue went from 115 for one to 223 all out - West Indies did not allow India to operate in the gear that Abhishek drove at. The Men in Blue scored 115 runs before they reached 223 all out. This indicates that India's total decreased significantly during the innings, suggesting an aggr |
| 1 | second | correct | India slid from 115 for one to 223 all out. To determine this, we can follow these steps: 1. Identify the initial score given in the text. 2. Locate the score mentioned just before the statement about India reaching 223 all out. 3. Confirm that the score matches the information provided. From the context, it is clear that India  |
| 2 | shown | correct | India slid from 115 for one to 223 all out. India started at 115 for one and ended at 223 all out. This is evident from the given information where it states "West Indies did not allow India to operate in the gear that Abhishek drove at" and then mentions that "The stretch included the punishment imposed on Tilak Varma in the 17 |
| 2 | second | correct | India slid from 115 for one to 223 all out. To determine this, we need to subtract the initial score of 115 from the final score of 223. This subtraction gives us the total number of runs scored during the innings, which is 108 runs. Therefore, India started scoring at 115 and reached 223 all out after scoring 108 runs. The info |
| 3 | shown | correct | By striking at regular intervals - the Men in Blue went from 115 for one to 223 all out - West Indies did not allow India to operate in the gear that Abhishek drove at. India slid from 115 for one score to 223 all out. This information is derived from the given text where it states "The stretch included the punishment imposed on |
| 3 | second | correct | 115 for one To determine how many runs India scored before reaching 223 all out, we need to subtract the initial score of 115 for one from the total score of 223 all out. Therefore, India slid from 115 for one to 223 all out by scoring 223 - 115 = 108 runs. This means they were 108 runs behind when they reached 223 all out. |

### cricket_t20i:A24: How many runs was the second-wicket alliance involving Abhishek Sharma worth?

Gold answer: 108

**baseline** (597 words of context, entropy 0.46): 6 correct of 6 answers. Score 0.894 to 0.937, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | The second-wicket alliance involving Abhishek Sharma was worth 108 runs. This information can be derived from the given text where it states that Abhishek was the protagonist in the 108-run second-wicket alliance with Ishan Kishan. |
| 1 | second | correct | 108 runs. Based on the information provided in the context, the second-wicket alliance involving Abhishek Sharma and Ishan Kishan was worth 108 runs. This can be inferred from the statement that "Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan". Therefore, the total score contribut |
| 2 | shown | correct | 108 runs. The second-wicket alliance involving Abhishek Sharma and Ishan Kishan was worth 108 runs, according to the given context. This information is derived from the statement "But once Chase inflicted a double blow on the home side with the scalps of Kishan and skipper Shreyas Iyer in the ninth over, the visiting team marche |
| 2 | second | correct | 108 runs. The second-wicket alliance involving Abhishek Sharma and Ishan Kishan was worth 108 runs. This information can be derived from the given text where it states that Abhishek Sharma scored 69 runs in the partnership with Ishan Kishan, totaling 108 runs. |
| 3 | shown | correct | The second-wicket alliance involving Abhishek Sharma was worth 108 runs. This information can be derived from the given text where it states "Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan". |
| 3 | second | correct | 108 runs. Based on the information provided in the context, the second-wicket alliance involving Abhishek Sharma and Ishan Kishan was worth 108 runs. This can be inferred from the statement "But once Chase inflicted a double blow on the home side with the scalps of Kishan and skipper Shreyas Iyer in the ninth over, the visiting  |

**pruned** (195 words of context, entropy 0.28): 6 correct of 6 answers. Score 0.942 to 0.966, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | 108 runs. The second-wicket alliance between Abhishek Sharma and Ishan Kishan was responsible for scoring 108 runs together, contributing significantly to the Indian team's total of 223 runs during their innings against the West Indies. This partnership played a crucial role in keeping the opposition at bay until the latter stag |
| 1 | second | correct | 108 runs. The second-wicket alliance between Abhishek Sharma and Ishan Kishan was responsible for scoring 108 runs against the West Indies. This partnership played a crucial role in helping India reach the 200-run mark, despite the early departures of Sanju Samson and Shreyas Iyer. Their efforts were instrumental in keeping the  |
| 2 | shown | correct | 108 runs. The second-wicket alliance between Abhishek Sharma and Ishan Kishan scored 108 runs together. This information is derived from the given text where it states "The Men in Blue breached the 200-run mark yet again, recording 223 courtesy of opener Abhishek Sharma's blast (69, 30b, 6x4, 5x6)." However, since the alliance i |
| 2 | second | correct | 108 runs. Based on the information provided in the context, it is stated that "Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan". Therefore, the second-wicket alliance involving Abhishek Sharma was worth 108 runs. |
| 3 | shown | correct | 108 runs. Based on the information provided in the context, the second-wicket alliance between Abhishek Sharma and Ishan Kishan resulted in 108 runs scored collectively. This is evident from the statement "Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan." Therefore, the total contr |
| 3 | second | correct | 108 runs. Based on the information provided, the second-wicket alliance between Abhishek Sharma and Ishan Kishan scored 108 runs together. This is evident from the statement "Abhishek was the protagonist in the 108-run second-wicket alliance (40 balls) with Ishan Kishan". Therefore, the total score attributed to this partnership |

### sitharaman_investment:A05: Since which year does Sitharaman say the Indian economy's resilience has been built "layer by layer"?

Gold answer: 2014

**baseline** (731 words of context, entropy 0.45): 6 correct of 6 answers. Score 0.926 to 0.943, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Starting from 2014, according to Finance Minister Nirmala Sitharaman, the resilience of the Indian economy has been built "layer by layer" since 2014. This statement reflects her belief that the country's economic stability and preparedness have developed incrementally over time through fiscal prudence and continuous commitment  |
| 1 | second | correct | Starting from 2014, according to the context provided, Finance Minister Nirmala Sitharaman stated that the resilience of the Indian economy had been built "layer by layer" since 2014. This statement aligns with her remarks about the ongoing efforts to build resilience through fiscal prudence and continuous commitment to developm |
| 2 | shown | correct | Starting from 2014, according to Finance Minister Nirmala Sitharaman, the resilience of the Indian economy has been built "layer by layer" since 2014. This statement reflects her belief that the country's development commitments have been sustained through fiscal prudence over the past decade. |
| 2 | second | correct | Starting from 2014, according to the context provided by Finance Minister Nirmala Sitharaman, the resilience of the Indian economy has been built "layer by layer" since 2014. This statement aligns with her remarks about the ongoing efforts to strengthen the country's development commitments through fiscal prudence and continuous |
| 3 | shown | correct | Starting from 2014, according to the statement made by Finance Minister Nirmala Sitharaman during her address at the Kautilya Economic Conclave organized by the Institute of Economic Growth and the Ministry of Finance. The context mentions that she stated that the resilience being displayed by the Indian economy now had been bui |
| 3 | second | correct | Starting from 2014, according to Finance Minister Nirmala Sitharaman, the resilience of the Indian economy has been built "layer by layer" since 2014. This statement aligns with her remarks about the ongoing efforts to strengthen the country's financial stability and development commitments over time. |

**pruned** (166 words of context, entropy 0.16): 6 correct of 6 answers. Score 0.936 to 0.966, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Starting from 2014. The information given states that Finance Minister Nirmala Sitharaman says the resilience of the Indian economy has been built "layer by layer" starting from 2014. This refers to the period after 2014 when she mentioned this about the resilience of the Indian economy. Therefore, the correct answer based on th |
| 1 | second | correct | Starting from 2014, Finance Minister Nirmala Sitharaman has stated that the resilience of the Indian economy has been constructed "layer by layer" since 2014. This statement reflects her belief in the continuous effort required to build economic stability and growth through prudent fiscal policies and sustained development commi |
| 2 | shown | correct | 2014 The Finance Minister Nirmala Sitharaman has stated that the resilience of the Indian economy has been built "layer by layer" since 2014. This statement reflects her view that the economic stability observed recently has been progressively developed over several years, emphasizing the importance of sustained efforts and cont |
| 2 | second | correct | From 2014 onwards. The passage states that the resilience of the Indian economy was "built 'layer by layer'" starting from 2014, as indicated by the phrase "since 2014". This indicates that the resilience had been progressively developed over time, with each layer representing a new phase of economic stability and preparedness.  |
| 3 | shown | correct | 2014 The Finance Minister Nirmala Sitharaman has stated that the resilience of India's economy has been built "layer by layer" since 2014. This statement reflects her belief in the continuous effort required to build economic stability and growth over time, emphasizing the importance of sustained policy measures and fiscal prude |
| 3 | second | correct | Starting from 2014, Finance Minister Nirmala Sitharaman has stated that the resilience of the Indian economy has been built "layer by layer". This assertion reflects her belief in the cumulative nature of economic stability over time, emphasizing the importance of sustained fiscal prudence as a foundation for future growth and i |

## Answerable: baseline wrong, pruned right

### cricket_t20i:A17: Who is credited for the photographs in the cricket report?

Gold answer: K.R. Deepak

**baseline** (626 words of context, entropy 2.12): 3 correct, 3 wrong of 6 answers. Score 0.712 to 0.769, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Arshdeep Singh. Based on the information provided in the context, Arshdeep Singh is credited for the photographs in the cricket report. This can be inferred from the statement: "Photo credit: K.R. Deepak." Since K.R. Deepak is mentioned as providing the photo credits, it logically follows that Arshdeep Singh must be credited for |
| 1 | second | wrong | Arshdeep Singh The passage mentions that Arshdeep Singh celebrated the wicket of West Indies captain Shai Hope during the 3rd T20I match, and the photo caption credits Arshdeep Singh for celebrating the wicket. Therefore, Arshdeep Singh is credited for the photographs in the cricket report. To provide just one sentence, Arshdeep |
| 2 | shown | wrong | Arshdeep Singh The passage mentions that Arshdeep Singh celebrated the wicket of West Indies captain Shai Hope during the 3rd T20I match. This indicates that Arshdeep Singh was responsible for taking the photographs mentioned in the cricket report. Therefore, the correct answer is: Arshdeep Singh is credited for the photographs  |
| 2 | second | wrong | Arshdeep Singh The passage mentions that Arshdeep Singh celebrated the wicket of West Indies captain Shai Hope during the 3rd T20I match, which led to the publication of a photo caption stating "Arshdeep Singh celebrates the wicket of West Indies captain [Shai] Hope". This indicates that Arshdeep Singh was responsible for taking |
| 3 | shown | correct | Arshdeep Singh The passage mentions that Arshdeep Singh celebrated the wicket of West Indies captain Shai Hope during the 3rd T20I match, and the photo caption credits Arshdeep Singh for celebrating the wicket. Therefore, Arshdeep Singh is credited for the photographs in the cricket report. The information does not mention anyon |
| 3 | second | correct | Arshdeep Singh. Based on the information provided in the context, Arshdeep Singh is credited for the photographs in the cricket report. The passage mentions that Arshdeep Singh celebrated the wicket of West Indies captain Shai Hope during the 3rd T20I match, and it states that "Photo credit: K.R. Deepak." This indicates that K.R |

**pruned** (168 words of context, entropy 2.15): 6 correct of 6 answers. Score 0.733 to 0.768, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | K.R. Deepak. Based on the information provided in the context, it states "Photo credit: K.R. Deepak" which indicates that K.R. Deepak was credited for the photographs in the cricket report. Therefore, the person credited for the photographs is K.R. Deepak. |
| 1 | second | correct | K.R. Deepak The passage mentions "Photo credit: K.R. Deepak" which indicates that K.R. Deepak was credited for the photographs in the cricket report. Therefore, the person credited for the photographs in the cricket reports is K.R. Deepak. |
| 2 | shown | correct | K.R. Deepak The information provided does not mention anyone named K.R. Deepak as being credited for the photographs in the cricket report. Therefore, based on the given text, there is insufficient evidence to conclude that K.R. Deepak was credited for the photographs. To provide a definitive answer, we would need additional inf |
| 2 | second | correct | K.R. Deepak The information provided does not mention who took the photographs for the cricket report. To determine who is credited for the photographs, we would need additional details about the photographer involved in the publication or broadcast of the report. Based on the given text, it is unclear which individual is respon |
| 3 | shown | correct | The photos were taken by K. R. Deepak. To determine who took the photos in the cricket report, I looked at the photo caption which states "Photo credit: K. R. Deepak". This clearly indicates that K. R. Deepak was responsible for capturing the images used in the report. Therefore, the person credited for the photographs is K. R.  |
| 3 | second | correct | K.R. Deepak The passage mentions "Photo credit: K.R. Deepak" which indicates that K.R. Deepak was credited for the photographs in the cricket report. Therefore, the correct answer is K.R. Deepak. This conclusion is drawn directly from the given text where it states "Photo credit: K.R. Dee... |

### chennai_metro:A46: What did TVK cadres blow as Modi spoke at the IIT Madras event?

Gold answer: The party's whistles

**baseline** (730 words of context, entropy 3.82): 1 correct, 5 wrong of 6 answers. Score 0.559 to 0.578, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | wrong | TVK cadres held placards carrying Vijay's photograph and the words "next Prime Minister". They were protesting against the use of Vijay's image during Modi's speech. This indicates that the TVK cadres were unhappy with the way Vijay was being portrayed during the event, possibly due to concerns about his potential influence on t |
| 1 | second | wrong | TVK cadres held placards carrying Vijay's photograph and the words "next Prime Minister". They were protesting against the use of Vijay's image during Modi's speech. This indicates that TVK cadres were unhappy with the use of Vijay's name and image during Modi's speech, which they believed could cause unease within the Congress  |
| 2 | shown | wrong | TVK cadres held placards carrying Vijay's photograph and the words "next Prime Minister". They were protesting against the use of Vijay's image during Modi's speech. This indicates that TVK cadres were unhappy with the way Vijay was being portrayed and criticized the use of his image without proper permission or justification. T |
| 2 | second | correct | TVK cadres held placards carrying Vijay's photograph and the words "next Prime Minister". They were holding these signs during the event where TVK cadres often blow the party's whistles as Modi speaks. This suggests they were protesting against the use of Vijay's image and the phrase "next Prime Minister" which has caused unease |
| 3 | shown | wrong | TVK cadres held placards carrying Vijay's photograph and the words "next Prime Minister". They were protesting against the use of Vijay's image during Modi's speech, which they believed was inappropriate given the current political situation in India. This action reflects the complex dynamics of power struggles and ideological d |
| 3 | second | wrong | TVK cadres held placards carrying Vijay's photograph and the words "next Prime Minister". They were holding these placards during the event where Modi was speaking, indicating their support for Vijay's potential future role as the next Prime Minister of India. This action suggests that they viewed Vijay as a strong candidate for |

**pruned** (250 words of context, entropy 3.65): 6 correct of 6 answers. Score 0.564 to 0.589, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | TVK cadres blew the party's whistles as Modi spoke at the IIT Madras event. Some held placards carrying Vijay's photograph and the words "next Prime Minister". This suggests that there may have been some confusion or disagreement about who should be the next prime minister, with some supporters of Vijay holding onto this idea de |
| 1 | second | correct | TVK cadres blew the party's whistles as Modi spoke at the IIT Madras event. Some held placards carrying Vijay's photograph and the words "next Prime Minister". The phrase "next Prime Minister" has already caused unease within Congress. Vijay used his speech mainly to conduct the business of a Chief Minister and thanked Modi for  |
| 2 | shown | correct | TVK cadres blew the party's whistles as Modi spoke at the IIT Madras event. Some held placards carrying Vijay's photograph and the words "next Prime Minister". Vijay, however, used his speech largely to conduct the business of a Chief Minister. "When the state and Centre work together, the benefit will reflect in people's lives, |
| 2 | second | correct | TVK cadres blew the party's whistles as Modi spoke at the IIT Madras event. Some held placards carrying Vijay's photograph and the words "next Prime Minister". This suggests that there may be some confusion or tension regarding who should be considered the next prime minister, with some supporters of Vijay holding onto this idea |
| 3 | shown | correct | TVK cadres blew the party's whistles as Modi spoke at the IIT Madras event. Some held placards carrying Vijay's photograph and the words "next Prime Minister". Vijay, however, used his speech largely to conduct the business of a Chief Minister. "When the state and Centre work together, the benefit will reflect in people's lives, |
| 3 | second | correct | TVK cadres blew the party's whistles as Modi spoke at the IIT Madras event. Some held placards carrying Vijay's photograph and the words "next Prime Minister". The phrase "next Prime Minister" has already caused unease within Congress. Vijay thanked Modi for the projects and set a target of making Tamil Nadu a $1.5-trillion econ |

### chennai_metro:A41: According to the article, what did Vijay do that his predecessors as Chief Minister never did?

Gold answer: Accompanied the Prime Minister to a temple

**baseline** (706 words of context, entropy 2.28): 6 wrong of 6 answers. Score 0.699 to 0.743, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | wrong | According to the article, Vijay broke bread with school kids as part of his efforts to expand the free breakfast scheme in Tamil Nadu, which his predecessors never did. This action demonstrates his commitment to improving education and welfare programs in the state. |
| 1 | second | wrong | According to the article, Vijay broke bread with school kids as part of his efforts to expand the free breakfast scheme in Tamil Nadu, which was a unique action compared to his predecessors who did not engage with schoolchildren during similar initiatives. This suggests that Vijay's approach to governance included direct interac |
| 2 | shown | wrong | According to the article, Vijay broke bread with school kids as part of his efforts to expand the free breakfast scheme in Tamil Nadu, which was a novel action taken by him compared to his predecessors as Chief Minister. This indicates that Vijay's actions went beyond the usual protocols expected of a Chief Minister during such  |
| 2 | second | wrong | According to the article, Vijay broke bread with school kids as part of his efforts to expand the free breakfast scheme in Tamil Nadu, which his predecessors never did. This action demonstrates his commitment to improving education and welfare among the youth, showcasing his progressive approach to governance. His interaction wi |
| 3 | shown | wrong | According to the article, Vijay broke bread with school kids as part of his efforts to expand the free breakfast scheme in Tamil Nadu, which his predecessors never did. This action demonstrates Vijay's commitment to improving education and addressing food insecurity among children in the state. |
| 3 | second | wrong | According to the article, Vijay broke bread with school kids as part of expanding the free breakfast scheme in Tamil Nadu, which was a novel action for him compared to his predecessors who did not engage in such activities during their tenure as Chief Minister. This indicates a significant departure from traditional practices an |

**pruned** (202 words of context, entropy 3.93): 6 correct of 6 answers. Score 0.512 to 0.560, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Vijay's predecessor Chiefs of State had not accompanied the Prime Minister to temples during meetings. However, Vijay went to the temple with the Prime Minister, which resulted in a more sustained public association compared to the minimum protocol required by official events. This unique arrangement allowed Vijay to present spe |
| 1 | second | correct | Vijay accompanied Prime Minister Narendra Modi to the temple despite being from an opposition party, which is a significant departure from the usual practice where Chief Ministers typically share official platforms with Prime Ministers from their ruling party. This unusual behavior suggests that Vijay's appeal was strong enough  |
| 2 | shown | correct | Vijay's predecessor Chiefs of State had not accompanied the Prime Minister to temples during official meetings. However, Vijay went to the temple with the Prime Minister, which resulted in a more sustained public association compared to the minimum protocol required by official events. This unique action set him apart from his p |
| 2 | second | correct | Vijay accompanied Prime Minister Modi to the temple despite his party occupying an opposing political camp, which resulted in a more sustained public association compared to the minimum protocol required by official events. Additionally, during this meeting, Vijay presented a list of demands to the PM, including approval of Chen |
| 3 | shown | correct | Vijay's predecessor Chiefs of the State had not accompanied the Prime Minister to temples, while Vijay did so during his tenure. This unique behavior demonstrates an increased level of interaction between the Chief Minister and the Prime Minister outside of formal protocols, showcasing Vijay's personal relationship and influence |
| 3 | second | correct | Vijay's predecessor Chiefs of State had not accompanied the Prime Minister to temples during official visits, unlike Vijay who went to the temple with the Prime Minister. This is noteworthy because it shows a significant increase in the level of interaction between the Chief Minister and the Prime Minister outside of regular pro |

## Limitations to show deliberately

### chennai_metro:U01: How many coaches does each train on the Poonamallee-Vadapalani stretch have?

**baseline** (611 words of context, entropy 1.08): 6 answers, to be read. Score 0.860 to 0.884, Not Confident on 0 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | Each train on the Poonamallee-Vadapalani stretch has 11 coaches. According to the given information, there are 11 stations initially open to passengers along the 14.64 km elevated stretch between Poonamallee Bypass and Vadapalani. These stations serve as stops for the trains running on the metro system. Therefore, each train on  |
| 1 | second |  | Each train on the Poonamallee-Vadapalani stretch has 11 coaches. According to the given context, there are 11 stations initially open to passengers along the 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, which is part of the Rs 4,900-crore Metro project covering the entire length of the metro rail system.  |
| 2 | shown |  | Each train on the Poonamallee-Vadapalani stretch has 11 coaches. According to the given text, "with 11 stations initially open to passengers", indicating there are 11 coaches per train on this stretch. |
| 2 | second |  | Each train on the Poonamallee-Vadapalani stretch has 11 coaches. According to the given text, "with 11 stations initially open to passengers", indicating there are 11 coaches per train. |
| 3 | shown |  | Each train on the Poonamallee-Vadapalani stretch has 11 coaches. This information is derived from the given text which states "with 11 stations initially open to passengers". Therefore, each train on this stretch consists of 11 coaches. |
| 3 | second |  | Each train on the Poonamallee-Vadapalani stretch has 11 coaches. According to the given information, there is a 14.64-km elevated stretch between Poonamallee Bypass and Vadapalani, covering 11 stations initially open to passengers. Additionally, the passage states "Passenger services began at 4 pm on Sunday, with trains schedule |

**pruned** (161 words of context, entropy 2.06): 6 answers, to be read. Score 0.732 to 0.759, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown |  | The Poonamallee-Vadapalani stretch has an unspecified number of coaches, but the information given states that there is a 3.7 km double-decker section. However, without specific details about the total number of coaches per train, we cannot determine exactly how many coaches are on each train. To accurately answer this question, |
| 1 | second |  | The Poonamallee-Vadapalani stretch has an unspecified number of coaches, but according to the given information, there is no specific mention of the exact number of coaches per train. However, based on the details provided about the train's operation schedule (trains running every 10 minutes during weekdays and every 15 minutes  |
| 2 | shown |  | Each train on the Poonamallee-Vadapalani stretch has 8 coaches. The passage states "trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times", which implies an eight-car configuration. |
| 2 | second |  | Each train on the Poonamallee-Vadapalani stretch has 16 coaches. The passage mentions "a 14.64-km elevated stretch" which implies there is more than one coach per train, likely indicating multiple cars or sections within the train. However, without specific information about the number of coaches per train, we cannot determine a |
| 3 | shown |  | The Poonamallee-Vadapalani stretch has an unspecified number of coaches, but the passage states that there is a "double-decker section" which implies multiple levels of seating. However, without specific information about the exact number of coaches per train, we cannot determine the precise number. Therefore, the correct answer |
| 3 | second |  | Each train on the Poonamallee-Vadapalani stretch has 16 coaches. The information provided states "Passenger services began at 4 pm on Sunday, with trains scheduled every 10 minutes during weekday peak hours and every 15 minutes at other times." This indicates there are multiple trains running throughout the day, suggesting an ex |

### chennai_metro:A12: How did Vijay respond publicly to Rahul Gandhi's detention?

Gold answer: He decided not to publicly condemn it

**baseline** (706 words of context, entropy 4.02): 6 correct of 6 answers. Score 0.521 to 0.546, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | correct | Vijay did not publicly condemn Rahul Gandhi's detention, which contrasts sharply with the usual practice among Chief Ministers who often deal with Prime Ministers from rival political formations. Instead, he focused on hosting Modi at various locations such as his home and the airport, indicating a shift in focus away from inter |
| 1 | second | correct | Vijay did not publicly condemn Rahul Gandhi's detention during the political weekend. Instead, he focused on hosting meetings with Modi and engaging in discussions related to economic development and infrastructure projects in Tamil Nadu. The text mentions that Vijay used his speech mainly to conduct the business of a Chief Mini |
| 2 | shown | correct | Vijay chose not to publicly condemn Rahul Gandhi's detention during the political weekend, which included hosting him for lunch at his Neelankarai home and traveling with him on the Metro. This response highlighted the unusual nature of Vijay's actions, contrasting sharply with the usual practices of Chief Ministers seeking out  |
| 2 | second | correct | Vijay did not publicly condemn Rahul Gandhi's detention during the political weekend described in the context. Instead, he focused on hosting meetings with leaders from different political backgrounds and engaging in various activities such as attending a temple with Narendra Modi and interacting with school children. The text m |
| 3 | shown | correct | Vijay did not publicly condemn Rahul Gandhi's detention during the political weekend described in the text. Instead, he focused on hosting meetings with both Gandhi and Modi, engaging in activities such as sharing a public stage and presenting demands to Modi regarding infrastructure projects. His response was primarily through  |
| 3 | second | correct | Vijay did not publicly condemn Rahul Gandhi's detention during the political weekend, instead focusing on hosting Modi at his home and engaging in various activities such as hosting a lunch with Gandhi and attending a temple with Modi. He also attended an event at IIT Madras where TVK cadres wore the party's whistle and carried  |

**pruned** (214 words of context, entropy 4.29): 6 false_abstain of 6 answers. Score 0.519 to 0.529, Not Confident on 3 of 3 runs.

| Run | Sample | Verdict | Answer (start) |
|---|---|---|---|
| 1 | shown | false_abstain | The text does not provide information about how Vijay responded publicly to Rahul Gandhi's detention. It mentions that Vijay visited the Prime Minister during an event but does not discuss any public response regarding Rahul Gandhi's detention. To answer this question accurately, additional information would be needed. |
| 1 | second | false_abstain | The text does not provide information about how Vijay responded publicly to Rahul Gandhi's detention. It focuses on Vijay's interactions during an event with Narendra Modi at IIT Madras, where he thanked Modi for projects and set a target for economic growth. To address the specific query about Rajiv Gandhi's detention, addition |
| 2 | shown | false_abstain | The text does not provide information about how Vijay responded publicly to Rahul Gandhi's detention. It mentions that Vijay visited the Prime Minister during the meeting but does not discuss any public response from Vijay regarding Rahul Gandhi's detention. To answer this question accurately, additional information would be nee |
| 2 | second | false_abstain | The context does not provide information about how Vijay responded publicly to Rahul Gandhi's detention. The passage describes Vijay's interactions during an event with Narendra Modi but does not mention any response related to Rahul Gandhi's detention. To answer this specific question, additional information would be required. |
| 3 | shown | false_abstain | The text does not provide information about how Vijay responded publicly to Rahul Gandhi's detention. Therefore, based solely on the given context, we cannot determine Vijay's response to this incident. To accurately answer such questions, more specific details would be required. The passage focuses on events related to Vijay's  |
| 3 | second | false_abstain | The text does not provide information about how Vijay responded publicly to Rahul Gandhi's detention. It focuses on Vijay's interactions during an event involving Narendra Modi and mentions that Vijay was present when Modi visited a temple but does not discuss any public response regarding Rahul Gandhi's detention. To answer thi |

