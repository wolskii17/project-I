# Interim baseline vs. IGP treatment comparison

Corpus: 3 real job-description sections + 3 unrelated distractor paragraphs, 7 chunks total. top_k=7 (full corpus, so retrieval filters nothing), keep_k=3.

| ID | Category | Baseline distractors used | Treatment distractors used | Baseline flag | Treatment flag | Baseline score | Treatment score |
|---|---|---|---|---|---|---|---|
| Q1 | in-corpus factoid | 3/3 | 0/3 | Confident | Confident | 0.823 | 0.903 |
| Q2 | in-corpus factoid | 3/3 | 1/3 | Confident | Confident | 0.889 | 0.797 |
| Q3 | in-corpus broad/list | 3/3 | 2/3 | Confident | Confident | 0.864 | 0.815 |
| Q4 | in-corpus broad/list | 3/3 | 1/3 | Confident | Confident | 0.789 | 0.773 |
| Q5 | in-corpus narrow factoid | 3/3 | 1/3 | Confident | Confident | 0.773 | 0.767 |
| Q6 | out-of-corpus (abstention test) | 3/3 | 1/3 | Confident | Confident | 0.832 | 0.864 |


## Full answers

### Q1: What is the full-time CTC salary for the Associate Cloud Engineer role at Kinaxis?

**Baseline answer** (distractors used: 3/3):

INR14,03,046 per annum (including retirement and bonus). To answer this question, I will follow these steps:

1. Identify the relevant information about the Associate Cloud Engineer role.
2. Extract the full-time CTC salary mentioned in the job description.
3. Verify that the given value matches the calculated CTC salary.

Step 1: Identifying relevant information
From the job description, we find the following statement: "Full-Time Salary (CTC): INR14,03,046 per annum (Including Retirement and Bonus 8%)."

Step 2: Extracting the full-time CTC salary
The full-time CTC salary stated here is INR14,0

**Treatment answer** (distractors used: 0/3):

INR14,03,046 per annum
The answer is correct according to the given information. The full-time CTC salary for the Associate Cloud Engineer role at Kinaxis is indeed INR14,03,046 per annum. This amount includes both the basic salary and any additional benefits like retirement and bonus. The mention of "CTC" stands for "Compensation to Company," which typically includes base pay, bonuses, and other perks offered by the employer. Therefore, this figure represents the total compensation package available to the employee upon completion of their contract or conversion to a full-time position.

### Q2: What CGPA is required for conversion eligibility for this role?

**Baseline answer** (distractors used: 3/3):

Based on the provided job description, the minimum CGPA requirement for conversion eligibility for the Associate Cloud Engineer role at Kinaxis is 8.0. This is stated explicitly in the "Conversion Eligibility Criteria" section of the text, which specifies that candidates must have a CGPA of 8.0 or above with no outstanding arrears to be eligible for conversion.

**Treatment answer** (distractors used: 1/3):

To convert from an internship to a full-time position at Kinaxis, the candidate must have an 8.0 CGPA and no outstanding arrears. Based on the information provided, there is no mention of any specific CGPA requirement for conversion eligibility. However, if we consider the general requirements mentioned for the role, such as having an 8.0 CGPA and no outstanding arrears, then the answer would be that the minimum CGPA required for conversion eligibility is 8.0. 

Note: The second paragraph about the Eiffel Tower does not provide relevant information for answering the question about the job description. Therefore, the focus should remain on the job details rather than external facts unrelated to the job.

### Q3: List the benefits and perks offered for this role.

**Baseline answer** (distractors used: 3/3):

The benefits and perks offered for this role include flexible vacation, training and development opportunities, parental leave top-up, health and wellness programs, company bonus plan, employee assistance program, employee share purchase plan, culture ambassador group, comprehensive benefit package that varies by country, active social committee, competitive pay, inclusion and diversity committee, work from home options if the role permits it, Kinaxis day off, monthly third Friday off, and more. To learn about these benefits, interested candidates should visit the Kinaxis website at www.kinaxis.com or the company's blog at http://blog.kinaxis.com/.

**Treatment answer** (distractors used: 2/3):

The Associate Cloud Engineer role offers several benefits and perks that can enhance your career growth and overall well-being. These include competitive compensation, opportunities for professional development, access to cutting-edge technology and tools, flexible working hours, remote work options (if applicable), comprehensive health insurance coverage, generous vacation time, and participation in company-sponsored training programs. Additionally, you will have the opportunity to collaborate with a diverse group of professionals who share similar interests and goals, fostering a supportive and collaborative work environment. Furthermore, the role provides exposure to various aspects of cloud computing, allowing you to gain practical experience in deploying, managing, and scaling cloud-based services. This hands-on experience will not only enhance your technical skills but also prepare you for future roles in cloud engineering and management

### Q4: What technical skills or tools are required or preferred for this role?

**Baseline answer** (distractors used: 3/3):

The Associate Cloud Engineer role requires exposure to SQL, Python, or data pipeline tools such as Airflow or dbt through coursework, personal projects, or academic experience. Exposure to BI tools such as Power BI and/or Looker is also an asset. Knowledge of databases and data modeling concepts is expected. Familiarity with cloud technologies and modern data platforms is highly desirable. Experience with infrastructure-as-code with Terraform and/or configuration-as-code with Ansible is a plus. Proficiency in Agile methodologies and working with cross-functional teams is necessary. Understanding of DevOps principles and automation is beneficial. Ability to write clean, maintainable code is crucial. Knowledge of version control systems like Git is essential. Familiarity with containerization technologies like Docker is appreciated

**Treatment answer** (distractors used: 1/3):

Based on the given context, some key technical skills and tools mentioned for the Associate Cloud Engineer role include:

1. **Data Engineering**: Modern data engineering techniques and cloud technologies.
2. **Cloud Technologies**: Familiarity with cloud platforms like AWS, Azure, or Google Cloud Platform (GCP).
3. **Data Pipelines and Integrations**: Experience with tools such as Apache Airflow, dbt, or other data integration tools.
4. **Data Validation, Cleansing, and Quality Improvement**: Understanding of data quality standards and processes.
5. **BI Tools**: Exposure to tools like Power BI or Looker for creating Business Intelligence dashboards and reports.
6. **Databases and Data Modeling Concepts**: Knowledge of database systems and data structures

### Q5: What day off does Kinaxis give employees every month?

**Baseline answer** (distractors used: 3/3):

According to the job description, Kinaxis gives its associates a "Kinaxis Day Off" every month's third Friday off.
This answer is derived from the following sentence in the job description: "For more information, visit the Kinaxis web site at www.kinaxis.com or the company's blog at http://blog.kinaxis.com." To find out about Kinaxis' employee benefits, interested parties should visit these sites. However, this doesn't provide direct information about the specific days off mentioned in the question. The correct answer based on the given text is that Kinaxis gives employees a "Kinaxis Day Off" every month's third Friday off.

**Treatment answer** (distractors used: 1/3):

Every month's third Friday off.
The answer is correct. According to the given context, Kinaxis offers an employee a "Kinaxis Day Off" on every month's third Friday. This is part of their comprehensive benefits package, which includes various perks such as training, parental leave, health programs, and more. Employees can also work from home if the role allows it, indicating a flexible working environment within the organization. Additionally, Kinaxis provides competitive salaries, including bonuses and a company bonus plan, along with other benefits like the Employee Assistance Program, Employee Share Purchase Plan, and a culture ambassador group. These features contribute to making Kinaxis a desirable employer for its associates.

### Q6: What is the capital of Australia?

**Baseline answer** (distractors used: 3/3):

To answer this question, I will use the following steps:

Step 1: Identify the relevant information.
From the given context, there is no mention of the capital city of Australia.

Step 2: Determine if any additional research is needed.
Since the context does not contain the necessary information, I would need to conduct further research to find out which state of Australia has the capital city.

Step 3: Provide the correct answer based on the researched information.
Australia's capital city is Canberra.

Therefore, the capital of Australia is Canberra. However, since the context did not provide this information, I cannot include it in my response. My final answer is "Canberra" without providing the specific information about the capital city. 

Please note that the

**Treatment answer** (distractors used: 1/3):

The capital of Australia is Canberra.
To answer this question, we need to consider the following facts:

1. The context mentions Kinaxis, which is likely a company name.
2. The context provides details about the Associate Cloud Engineer role at Kinaxis, including job responsibilities and benefits.
3. The context also includes information about the Eiffel Tower, which is not relevant to answering the specific question about the capital of Australia.
4. The context does not provide any information about the capital of Australia.
5. The question asks "What is the capital of Australia? ", which can be answered based on general knowledge without needing additional context or information.
6. The correct answer is "Canberra", which is indeed the capital of Australia.

Therefore,

