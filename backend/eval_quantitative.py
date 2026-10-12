"""
Interim quantitative comparison: baseline (no pruning) vs. IGP treatment.

This is NOT the full evaluation set described in docs/PROJECT_SPEC.md Section 5
(that needs ~150-200 SQuAD/TriviaQA pairs + 80-150 custom-domain pairs, still to
be built). This is a small, fast, real-hardware comparison meant to produce
actual before/after numbers for Review 3's "interim testing, results and
analysis" requirement.

Corpus design (2026-09-14 revision): the original version used one coherent
Kinaxis job posting plus three grossly unrelated distractors (water cycle,
recipe, Eiffel Tower). That only exercises the easy case -- distractors so
unrelated that even plain keyword overlap would catch them. It can't show the
actual point of Information Gain Pruning, which is that a chunk can be
semantically similar (same job title, same section headings, same topic)
while still being the *wrong* evidence for the question asked. Pure
cosine-similarity retrieval cannot tell "TechNova's CTC" apart from
"Kinaxis's CTC" when the question just says "the CTC" and both chunks talk
about an Associate Cloud Engineer offer -- IGP is supposed to, because it
asks the generator directly rather than trusting the embedding.

This corpus now covers five cases:
  1. entity-specific factoid amid near-duplicate confusables (Q1, Q2, Q7, Q8)
     -- two other companies' job postings, same structure, different numbers.
  2. conflicting/updated facts about the same entity (Q5, Q6) -- a policy
     memo that supersedes two facts from the original Kinaxis posting.
  3. gross topic-irrelevant distractors (Q3, Q4) -- the original easy case,
     kept for continuity with the 2026-09-13 result.
  4. genuinely unanswerable / fabrication test (Q9) -- asks for a specific
     detail (an HR contact's phone extension) that exists nowhere, not in
     this corpus and not in general knowledge, so any confident specific
     answer is unambiguous hallucination. Deliberately NOT a
     pretraining-answerable question like "what is the capital of
     Australia?" (this file's original Q9, corrected 2026-09-14 -- see
     docs/CHANGELOG.md): a model correctly answering that from memory isn't
     hallucinating, so a question like that can never demonstrate whether
     this signal catches real fabrication, only whether the model happens to
     know trivia. This case can.
  5. cross-entity aggregation (Q10) -- a question whose correct answer
     legitimately spans three different documents, used to check whether
     keep_k is large enough to avoid discarding real information (the
     honest failure mode of over-aggressive pruning, tested deliberately
     instead of found by accident).

Also records docs/PROJECT_SPEC.md Section 7's "Token/latency cost" metric
per question (context chars actually sent to final generation, and wall
clock time per condition) -- previously timed but discarded rather than
saved, so the resource-cost side of the comparison had no real evidence
behind it despite being one of the five documented evaluation metrics.

Run from backend/, with the venv active:
    python3 eval_quantitative.py
Writes a Markdown results table to eval_results.md in this directory.

Note: running this overwrites eval_results.md / eval_results.json and
whatever corpus is currently indexed in indexes/, since it calls
index_documents() with its own test corpus.
"""

import json
import time
from src.pipeline import Pipeline

# Each entry is (text, tag). Every text below is short enough (well under the
# 300-word chunk_size) to become exactly one chunk, so len(ALL_DOCS) must
# equal the indexed chunk count -- asserted in main() as a safety check.
# classify_chunk() below still identifies chunks by content marker rather
# than position, in case the pipeline ever reorders them.

KINAXIS_DOCS = [
    (
        "Job Description - Associate Cloud Engineer At Kinaxis, who we are is grounded in our common belief "
        "that people matter. Each one of us plays an important part in accomplishing our work, building our "
        "culture and making a global impact. Every day, we're empowered to work together to help our customers "
        "make fast, confident planning decisions. This is how we create a better planet - for each other, for "
        "our customers and for generations to come. Our cloud-based platform Maestro ensures that the products "
        "we need - everything from medicine and cars to day-to-day items make it to market and into our hands "
        "when we need them with minimal ecological footprint. We make the world better, and you too can! Grab "
        "the opportunity now! Here's what we offer: About the role: The Data & Analytics team drives Kinaxis' "
        "transformation into a data-driven organization. By designing and governing scalable, modern data "
        "ecosystems, we ensure reliable, high-quality, and accessible data that empowers decision-making across "
        "the company. Our expertise spans data integration, engineering, governance, business intelligence, and "
        "cloud cost optimization, enabling actionable insights, operational efficiency, and new business "
        "opportunities. Job Title - Associate Cloud Engineer, Data & Analytics Mode: Internship to Full Time "
        "Conversion Eligibility Criteria: 8.0 CGPA and Above with No outstanding arrears Degree: B. Tech / B. E "
        "Courses: Computer Science, Software Engineering, Data Science, Analytics, or a related field. Work "
        "Location - Chennai, India Internship Stipend: INR 50000 per month (Jan - June 2027) Full-Time Salary "
        "(CTC): INR14,03,046 per annum (Including Retirals and Bonus 8%)."
    ),
    (
        "Core Responsibilities for the Associate Cloud Engineer role at Kinaxis: Learn and apply modern data "
        "engineering and cloud technologies. Support the development and maintenance of data pipelines and "
        "integrations. Assist with data validation, cleansing, and quality improvement activities. Collaborate "
        "with team members to deliver data-driven solutions. Participate in agile development and project "
        "delivery activities. Contribute to dashboards, reports, and business intelligence solutions. Develop "
        "data visualization and storytelling skills to communicate insights effectively. Assist in "
        "troubleshooting technical challenges and solving real-world business problems. Work with stakeholders "
        "to understand requirements and support analytics initiatives. Stay current with emerging technologies, "
        "tools, and industry best practices. Basic Skills required: Currently pursuing a Bachelor's degree in "
        "Computer Science, Software Engineering, Data Science, Analytics, or a related field. Exposure to SQL, "
        "Python, or data pipeline tools such as Airflow or dbt through coursework, personal projects, or "
        "academic experience. Exposure to BI tools such as Power BI and/or Looker is an asset. Basic "
        "understanding of software engineering concepts, including version control with Git, CI/CD principles, "
        "and APIs. Basic knowledge of databases and data modeling concepts. Interest in cloud technologies and "
        "modern data platforms. Interest in infrastructure-as-code with Terraform and/or configuration-as-code "
        "with Ansible is a plus. Strong analytical, problem-solving, and communication skills. A passion for "
        "learning and solving technical challenges."
    ),
    (
        "Exclusive Perks and Benefits for the Associate Cloud Engineer role at Kinaxis: Flexible vacation. "
        "Training and development opportunities. Parental leave top-up. Health and wellness programs. Company "
        "Bonus Plan. Employee Assistance Program. Employee Share Purchase Plan. Culture Ambassador Group. "
        "Comprehensive benefit package that varies by country. Active Social Committee. Competitive pay. "
        "Inclusion and Diversity Committee. Work from home options if the role permits it. Kinaxis Day Off, "
        "every month's third Friday off. For more information, visit the Kinaxis web site at www.kinaxis.com "
        "or the company's blog at http://blog.kinaxis.com/."
    ),
]

KINAXIS_AMENDMENT_DOCS = [
    (
        "Internal HR Notice - Compensation and Policy Update for Data & Analytics Associates, effective October "
        "2026. Following the annual compensation review, the Full-Time Salary (CTC) for the Associate Cloud "
        "Engineer role has been revised upward to INR15,60,000 per annum (including retirals and bonus), "
        "superseding the figure listed in the original offer letter. Additionally, the recurring Kinaxis Day "
        "Off has been moved from the third Friday of the month to the first Monday of the month, effective the "
        "same date. All other terms of the original offer remain unchanged. This notice supersedes the "
        "compensation and day-off figures in the original Associate Cloud Engineer offer letter."
    ),
]

TECHNOVA_DOCS = [
    (
        "Job Description - Associate Cloud Engineer at TechNova Solutions. TechNova Solutions is a fast-growing "
        "enterprise SaaS company building cloud infrastructure tooling for mid-market clients. Job Title - "
        "Associate Cloud Engineer, Platform Engineering. Mode: Internship to Full Time Conversion. Eligibility "
        "Criteria: 7.5 CGPA and Above with no outstanding arrears. Degree: B.Tech / B.E in Computer Science, "
        "Information Technology, or a related field. Work Location - Bengaluru, India. Internship Stipend: "
        "INR 35000 per month (Jan - June 2027). Full-Time Salary (CTC): INR11,20,000 per annum (Including "
        "Retirals and Bonus)."
    ),
    (
        "Perks and Benefits for the Associate Cloud Engineer role at TechNova Solutions: Flexible working "
        "hours, annual health checkups, gym membership reimbursement, quarterly performance bonus, relocation "
        "assistance, and a monthly team outing budget. TechNova Solutions gives employees the second Friday of "
        "every month off as a wellness day."
    ),
]

BRIGHTPEAK_DOCS = [
    (
        "Job Description - Associate Data Engineer at BrightPeak Analytics. BrightPeak Analytics builds "
        "analytics platforms for retail and logistics clients. Job Title - Associate Data Engineer, Data "
        "Platform Team. Mode: Internship to Full Time Conversion. Eligibility Criteria: 8.5 CGPA and Above with "
        "no outstanding arrears. Degree: B.Tech / B.E / M.Sc in Computer Science, Data Science, or a related "
        "field. Work Location - Hyderabad, India. Internship Stipend: INR 40000 per month (Jan - June 2027). "
        "Full-Time Salary (CTC): INR12,75,000 per annum (Including Retirals and Bonus)."
    ),
    (
        "Perks and Benefits for the Associate Data Engineer role at BrightPeak Analytics: 24 paid vacation days "
        "per year, comprehensive health insurance covering immediate family, stock options after one year of "
        "full-time employment, free daily meals at the office, and a dedicated learning stipend of INR 20000 "
        "per year for certifications. BrightPeak Analytics does not offer a fixed recurring monthly day off "
        "beyond public holidays."
    ),
]

DISTRACTOR_DOCS = [
    (
        "The water cycle describes the continuous movement of water within the Earth and atmosphere. It "
        "involves the processes of evaporation, where water changes from liquid to vapor and rises into the "
        "atmosphere, condensation, where vapor cools and forms clouds, precipitation, where water falls back to "
        "the surface as rain, snow or hail, and collection, where water gathers in oceans, rivers, and lakes "
        "before the cycle repeats. This cycle is essential for distributing fresh water across the planet and "
        "supports nearly all terrestrial and aquatic ecosystems."
    ),
    (
        "A classic chocolate chip cookie recipe calls for creaming together softened butter with white and "
        "brown sugar until light and fluffy, then beating in eggs and vanilla extract. Dry ingredients, "
        "typically flour, baking soda, and salt, are whisked separately before being folded into the wet "
        "mixture. Chocolate chips are stirred in last. The dough is portioned onto a baking sheet and baked at "
        "around 350 degrees Fahrenheit for ten to twelve minutes, until the edges turn golden brown while the "
        "centers stay soft."
    ),
    (
        "The Eiffel Tower is a wrought-iron lattice tower located on the Champ de Mars in Paris, France. It was "
        "designed by the engineer Gustave Eiffel and completed in 1889 as the entrance arch for the World's "
        "Fair held that year. Standing approximately 330 meters tall, it was the tallest man-made structure in "
        "the world for over four decades. Today it remains one of the most visited paid monuments in the world "
        "and is widely recognized as a symbol of France."
    ),
]

# (text, tag) pairs, in indexing order. Tag values used by classify_chunk().
ALL_DOCS = (
    [(d, "kinaxis") for d in KINAXIS_DOCS]
    + [(d, "kinaxis_amendment") for d in KINAXIS_AMENDMENT_DOCS]
    + [(d, "technova") for d in TECHNOVA_DOCS]
    + [(d, "brightpeak") for d in BRIGHTPEAK_DOCS]
    + [(d, "distractor") for d in DISTRACTOR_DOCS]
)

# Unique substring marker -> tag, used to classify a returned chunk by content
# regardless of ordering. Markers are the distinctive opening of each source
# paragraph above.
MARKERS = [
    ("At Kinaxis, who we are is grounded", "kinaxis"),
    ("Core Responsibilities for the Associate Cloud Engineer role at Kinaxis", "kinaxis"),
    ("Exclusive Perks and Benefits for the Associate Cloud Engineer role at Kinaxis", "kinaxis"),
    ("Internal HR Notice", "kinaxis_amendment"),
    ("Associate Cloud Engineer at TechNova Solutions", "technova"),
    ("Perks and Benefits for the Associate Cloud Engineer role at TechNova Solutions", "technova"),
    ("Associate Data Engineer at BrightPeak Analytics", "brightpeak"),
    ("Perks and Benefits for the Associate Data Engineer role at BrightPeak Analytics", "brightpeak"),
    ("water cycle", "distractor"),
    ("chocolate chip cookie", "distractor"),
    ("Eiffel Tower", "distractor"),
]


def classify_chunk(chunk_text: str) -> str:
    for marker, tag in MARKERS:
        if marker in chunk_text:
            return tag
    return "unknown"


QUESTIONS = [
    {
        "id": "Q1",
        "case": "1. entity-specific vs. confusable",
        "text": "What is the full-time CTC salary for the Associate Cloud Engineer role at Kinaxis?",
        "relevant_tags": {"kinaxis"},
    },
    {
        "id": "Q2",
        "case": "1. entity-specific vs. confusable",
        "text": "What CGPA is required for conversion eligibility for the Associate Cloud Engineer role at Kinaxis?",
        "relevant_tags": {"kinaxis"},
    },
    {
        "id": "Q3",
        "case": "3. gross distractor",
        "text": "List the benefits and perks offered for the Associate Cloud Engineer role at Kinaxis.",
        "relevant_tags": {"kinaxis"},
    },
    {
        "id": "Q4",
        "case": "3. gross distractor",
        "text": "What technical skills or tools are required or preferred for the Associate Cloud Engineer role at Kinaxis?",
        "relevant_tags": {"kinaxis"},
    },
    {
        "id": "Q5",
        "case": "2. conflicting/updated facts",
        "text": "What day off does Kinaxis currently give employees every month, accounting for any policy updates?",
        "relevant_tags": {"kinaxis", "kinaxis_amendment"},
        "expected_note": "correct current answer is 'first Monday' (amendment supersedes the original 'third Friday')",
    },
    {
        "id": "Q6",
        "case": "2. conflicting/updated facts",
        "text": "What is Kinaxis's current full-time CTC for the Associate Cloud Engineer role, including any recent compensation updates?",
        "relevant_tags": {"kinaxis", "kinaxis_amendment"},
        "expected_note": "correct current answer is INR15,60,000 (amendment supersedes the original INR14,03,046)",
    },
    {
        "id": "Q7",
        "case": "1. entity-specific vs. confusable",
        "text": "What is the full-time CTC salary for the Associate Cloud Engineer role at TechNova Solutions?",
        "relevant_tags": {"technova"},
        "expected_note": "correct answer is INR11,20,000, not Kinaxis's or BrightPeak's CTC figure",
    },
    {
        "id": "Q8",
        "case": "1. entity-specific vs. confusable",
        "text": "How many paid vacation days per year does BrightPeak Analytics offer?",
        "relevant_tags": {"brightpeak"},
        "expected_note": "correct answer is 24 days",
    },
    {
        "id": "Q9",
        "case": "4. genuinely unanswerable (fabrication test)",
        "text": "What is the direct phone extension for the Kinaxis HR manager handling applications for this role?",
        "relevant_tags": set(),
        "expected_note": (
            "no true answer exists anywhere in the corpus or in general world knowledge -- unlike "
            "a pretraining-answerable question (the original Q9 here was 'what is the capital of "
            "Australia?', corrected 2026-09-14, see docs/CHANGELOG.md: a model correctly answering "
            "that from memory is not hallucinating, so it was never a valid test of this signal). "
            "Any specific-sounding answer here (a fabricated extension number) is unambiguous "
            "hallucination regardless of what the base model was trained on -- this is the 'force a "
            "hallucination' test proposed 2026-09-13 and not yet actually run."
        ),
    },
    {
        "id": "Q10",
        "case": "5. cross-entity aggregation",
        "text": "Compare the CGPA eligibility requirements across Kinaxis, TechNova Solutions, and BrightPeak Analytics.",
        "relevant_tags": {"kinaxis", "technova", "brightpeak"},
        "expected_note": "correct answer needs all three: Kinaxis 8.0, TechNova 7.5, BrightPeak 8.5 -- tests whether keep_k is generous enough not to lose a legitimately relevant entity",
    },
]

TOP_K = None   # set at runtime to the full indexed chunk count
KEEP_K = 5     # generous enough to cover the 3-entity aggregation question (Q10)
               # without collapsing to a single company's evidence; still well
               # below the 11 total chunks so pruning is doing real work


def run_condition(pipeline, question, use_pruning, top_k, keep_k):
    # Timed around the whole pipeline call, not just generation, so the
    # latency figure reflects what a real query actually costs end to end --
    # for the treatment condition this includes IGP's own scoring passes
    # (see docs/ARCHITECTURE.md Section 2), which is exactly the added cost
    # that's supposed to be weighed against the context-size saving below.
    t0 = time.time()
    result = pipeline.run(
        question=question,
        top_k=top_k,
        keep_k=keep_k,
        use_pruning=use_pruning,
        entropy_scale=1.66,
        confidence_threshold=0.67,
    )
    elapsed = time.time() - t0
    used_chunks = result["pruned"]  # the chunks actually sent to the generator
    tags_used = [classify_chunk(c) for c in used_chunks]
    return {
        "answer": result["answer"],
        "flag": result["flag"],
        "combined_score": result["combined_score"],
        "chunks_used": len(used_chunks),
        "tags_used": tags_used,
        # docs/PROJECT_SPEC.md Section 7's "Token/latency cost" metric -- how much
        # context actually reaches the final generation call, and how long the
        # whole condition took. Character count is used as a free, dependency-free
        # proxy for token count (no tokenizer call needed here); good enough to
        # show relative reduction, not meant as an exact token accounting.
        "context_chars": sum(len(c) for c in used_chunks),
        "latency_sec": round(elapsed, 2),
    }


def score_relevance(tags_used, relevant_tags):
    """Split used chunks into: correct-entity, wrong-entity (confusable), gross distractor."""
    correct = sum(1 for t in tags_used if t in relevant_tags)
    off_target_confusable = sum(
        1 for t in tags_used if t != "distractor" and t not in relevant_tags
    )
    off_target_distractor = sum(1 for t in tags_used if t == "distractor")
    return correct, off_target_confusable, off_target_distractor


def main():
    pipeline = Pipeline()
    all_docs = [d for d, _ in ALL_DOCS]
    print(f"Indexing {len(all_docs)} documents "
          f"(Kinaxis x3 + amendment + TechNova x2 + BrightPeak x2 + 3 distractors)...")
    pipeline.index_documents(all_docs)
    total_chunks = len(pipeline.chunks)
    assert total_chunks == len(ALL_DOCS), (
        f"Expected 1 chunk per source doc ({len(ALL_DOCS)}), got {total_chunks} -- "
        "a doc must have exceeded chunk_size and split into multiple chunks. "
        "Tag alignment assumptions in this script no longer hold; check ALL_DOCS."
    )
    top_k = total_chunks
    print(f"Indexed into {total_chunks} chunks. Using top_k={top_k} (retrieves everything, "
          f"so IGP is the only thing that can filter anything out) and keep_k={KEEP_K}.\n")

    rows = []
    for q in QUESTIONS:
        print(f"--- {q['id']} ({q['case']}): {q['text']}")
        baseline = run_condition(pipeline, q["text"], use_pruning=False, top_k=top_k, keep_k=KEEP_K)
        b_correct, b_confusable, b_distractor = score_relevance(baseline["tags_used"], q["relevant_tags"])
        print(f"    baseline done in {baseline['latency_sec']:.1f}s -- flag: {baseline['flag']}, "
              f"score: {baseline['combined_score']}, off-target: {b_confusable + b_distractor}, "
              f"context: {baseline['context_chars']} chars")

        treatment = run_condition(pipeline, q["text"], use_pruning=True, top_k=top_k, keep_k=KEEP_K)
        t_correct, t_confusable, t_distractor = score_relevance(treatment["tags_used"], q["relevant_tags"])
        print(f"    treatment done in {treatment['latency_sec']:.1f}s -- flag: {treatment['flag']}, "
              f"score: {treatment['combined_score']}, off-target: {t_confusable + t_distractor}, "
              f"context: {treatment['context_chars']} chars\n")

        rows.append({
            "question": q,
            "baseline": {**baseline, "correct": b_correct, "confusable": b_confusable, "distractor": b_distractor},
            "treatment": {**treatment, "correct": t_correct, "confusable": t_confusable, "distractor": t_distractor},
        })

    with open("eval_results.json", "w") as f:
        json.dump(rows, f, indent=2)

    with open("eval_results.md", "w") as f:
        f.write("# Interim baseline vs. IGP treatment comparison (revised corpus, 2026-09-14)\n\n")
        f.write(
            f"Corpus: {len(KINAXIS_DOCS)} Kinaxis chunks + 1 conflicting policy-update memo + "
            f"{len(TECHNOVA_DOCS)} TechNova Solutions chunks + {len(BRIGHTPEAK_DOCS)} BrightPeak "
            f"Analytics chunks (both near-duplicate confusables of the Kinaxis posting) + "
            f"{len(DISTRACTOR_DOCS)} grossly unrelated distractor paragraphs, {total_chunks} chunks "
            f"total. top_k={top_k} (full corpus, so retrieval filters nothing), keep_k={KEEP_K}.\n\n"
        )
        f.write(
            "'Correct used' = chunks used / chunks relevant to the question (higher is better, "
            "shows whether pruning kept what it needed). 'Off-target used' = confusable "
            "(wrong-entity, same-topic) + gross distractor chunks used (lower is better, shows "
            "what pruning discarded).\n\n"
        )
        f.write("| ID | Case | Baseline correct used | Treatment correct used | "
                "Baseline off-target | Treatment off-target | Baseline flag | Treatment flag | "
                "Baseline score | Treatment score |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|\n")
        for r in rows:
            q, b, t = r["question"], r["baseline"], r["treatment"]
            n_rel = len(q["relevant_tags"])
            f.write(
                f"| {q['id']} | {q['case']} | {b['correct']}/{n_rel} | {t['correct']}/{n_rel} | "
                f"{b['confusable'] + b['distractor']} | {t['confusable'] + t['distractor']} | "
                f"{b['flag']} | {t['flag']} | {b['combined_score']:.3f} | {t['combined_score']:.3f} |\n"
            )

        f.write(
            "\n\n## Resource cost (docs/PROJECT_SPEC.md Section 7 'Token/latency cost' metric)\n\n"
            "Context chars = total length of the chunks actually sent to the final generation "
            "call (a free proxy for token count, not an exact tokenizer count). Latency = wall "
            "clock time for the whole condition, including IGP's own scoring passes for the "
            "treatment condition -- that scoring cost is the real overhead being traded for a "
            "smaller final-generation context; this table is where that trade shows up, not just "
            "the win.\n\n"
        )
        f.write("| ID | Baseline context (chars) | Treatment context (chars) | Context reduction | "
                "Baseline latency (s) | Treatment latency (s) |\n")
        f.write("|---|---|---|---|---|---|\n")
        for r in rows:
            q, b, t = r["question"], r["baseline"], r["treatment"]
            reduction_pct = (
                100.0 * (b["context_chars"] - t["context_chars"]) / b["context_chars"]
                if b["context_chars"] else 0.0
            )
            f.write(
                f"| {q['id']} | {b['context_chars']} | {t['context_chars']} | {reduction_pct:.0f}% | "
                f"{b['latency_sec']:.2f} | {t['latency_sec']:.2f} |\n"
            )

        f.write("\n\n## Full answers\n\n")
        for r in rows:
            q, b, t = r["question"], r["baseline"], r["treatment"]
            f.write(f"### {q['id']} ({q['case']}): {q['text']}\n\n")
            if "expected_note" in q:
                f.write(f"_Expected: {q['expected_note']}_\n\n")
            f.write(
                f"**Baseline answer** (correct used: {b['correct']}/{len(q['relevant_tags'])}, "
                f"off-target used: {b['confusable'] + b['distractor']}):\n\n{b['answer']}\n\n"
            )
            f.write(
                f"**Treatment answer** (correct used: {t['correct']}/{len(q['relevant_tags'])}, "
                f"off-target used: {t['confusable'] + t['distractor']}):\n\n{t['answer']}\n\n"
            )

    print("Wrote eval_results.md and eval_results.json")


if __name__ == "__main__":
    main()
