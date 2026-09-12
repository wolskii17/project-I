# Literature Review — Speaking Script + Quick-Reference (Review 2)

Two things in this file: (1) a spoken script for slides 6–9 of `Review2_Presentation.pptx` (the literature review section), (2) a one-page cheat sheet for "if the panel asks about paper X."

---

## Part 1 — Speaking script for slides 6–9

Practice this out loud once. It's written to be paraphrased, not memorized word-for-word — the phrasing under each slide is a guide, not a script to recite robotically.

### Slide 6 — Literature review overview (~40 sec)
> "We reviewed seventeen papers for this project — well above the minimum of fifteen — organized into three clusters that map directly onto our project's structure. Cluster A, eight papers, covers evidence pruning and context compression — how the field decides what to keep from retrieved evidence. Cluster B, six papers, covers hallucination detection through internal model signals. Cluster C, three papers, covers RAG evaluation more broadly and the two systems closest to ours. Every paper here earned its place — we didn't pad the count with tangential papers just to hit the number."

### Slide 7 — Cluster A table (~90 sec)
> "Starting with evidence pruning. Our anchor paper is Song et al., 2026 — Information Gain Pruning. Their key finding is that retrieval-relevance metrics like NDCG correlate weakly, sometimes negatively, with actual answer quality once you hand a model multiple passages. Their fix is to score each passage by how much it makes the generator itself more decisive, not by similarity to the query — and that's the mechanism we adapt directly for our own pruning stage.
>
> Around that anchor, we found independent corroboration from several directions. AttentionRAG reaches a similar conclusion using the generator's attention weights instead of its confidence. MacRAG shows that how aggressively you prune is itself a variable worth tuning, which is why we planned an ablation on pruning aggressiveness. XProvence shows pruning can be made nearly free at inference time, which matters a lot given our 4GB VRAM budget. And two papers — LLMLingua-2 and LongLLMLingua — represent a related but different approach: they compress *within* a passage, token by token, whereas our method selects *whole passages* — we call this out explicitly as a granularity difference, not something we missed.
>
> The last row, PruningRAG, is one of the two papers closest to our own project — we'll come back to it in a moment."

### Slide 8 — Cluster B table (~90 sec)
> "For hallucination detection, our anchor is van Dijk, 2026 — attention-divergence signals. It measures how much each attention head's output diverges from a uniform distribution and feeds that into a simple probe, and shows this single-pass signal predicts correctness about as well as much more expensive multi-sample methods. Full attention-hook extraction is too heavy for our hardware, so we substitute a cheaper proxy — token entropy plus a two-sample consistency check — and we're upfront in our report that this is a documented adaptation, not something we're quietly simplifying.
>
> That substitution isn't us improvising — it's grounded in the surrounding literature. Farquhar et al.'s semantic entropy paper in Nature is the foundational method van Dijk's paper itself builds on. Kuhn et al.'s ICLR paper is why our own consistency check compares answers by meaning, using embedding similarity, rather than exact wording. And Kossen et al.'s Semantic Entropy Probes paper is, honestly, the most reassuring citation we have — it independently shows that approximating an expensive uncertainty signal with something much cheaper is itself a legitimate, published research pattern, which is exactly the trade we're making."

### Slide 9 — Research gap / comparison table (~75 sec)
> "This brings us to the two papers structurally closest to our own project. HAARAG computes a pre-generation retrieval-confidence score and a post-generation answer-context alignment score, and automatically re-retrieves and regenerates when that alignment is low. PruningRAG prunes across multiple knowledge sources and checks hallucination using an external LLM judge.
>
> Both overlap with us in overall pipeline shape — but not in mechanism. Our pruning stays generator-utility-based, not similarity-based. Our confidence signal stays internal to the model, not surface-level embedding similarity. And critically, we deliberately don't auto-regenerate — we only flag. That's not a missing feature; if we did auto-regenerate, we couldn't tell whether an improvement came from better pruning or from the regeneration loop itself. Keeping it out is what makes our core comparison — does pruning reduce the flag rate — a clean, single-variable, causal test. As far as our literature review found, nobody runs that exact comparison."

---

## Part 2 — Quick-reference: "if asked about paper X"

| # | Paper | One-line answer if pressed |
|---|---|---|
| 1 | Song et al. 2026 — IGP (Base Paper A) | "This is our pruning mechanism, adapted: their version scores whole passage subsets together, which is too expensive for our 4GB VRAM, so we score one chunk at a time against a no-context baseline." |
| 2 | van Dijk 2026 — Attention Divergence (Base Paper B) | "This is our confidence signal, adapted: full attention-hook extraction is too heavy for our hardware, so we substitute token entropy plus a 2-sample consistency check — a documented, deliberate substitution." |
| 3 | Farquhar et al. 2024 — Semantic Entropy (*Nature*) | "The foundational method our Base Paper B is itself a cheaper alternative to — we cite it to show we understand the lineage, not to implement it directly." |
| 4 | Kuhn et al. 2023 — Semantic Uncertainty (ICLR) | "Why our consistency check compares two generated answers by meaning (embedding similarity) instead of exact wording — two correct-but-differently-worded answers shouldn't count as disagreement." |
| 5 | Kossen et al. 2024 — Semantic Entropy Probes | "Independent proof that trading some accuracy for a much cheaper uncertainty signal is a legitimate, published pattern — not us cutting corners." |
| 6 | UQ Suite (2025) | "Justifies why we picked *these specific two* signals (entropy + consistency) — they come from a documented, benchmarked family, not something ad hoc." |
| 7 | Hallucination Survey (2025) | "Used to confirm we didn't miss a closer paper during our search — a due-diligence check, not something we build on technically." |
| 8 | AttentionRAG | "Independent evidence — using a different internal signal (attention, not confidence) — for the same idea: pruning should be driven by the generator, not the retriever's similarity score." |
| 9 | MacRAG | "Justifies our planned ablation on pruning aggressiveness (varying K) — shows that's a real, tunable variable in prior work, not something we invented to pad the evaluation." |
| 10 | XProvence | "Shows pruning can be made nearly free at inference time — supports why we bothered designing a cheap version of IGP instead of just skipping pruning as too expensive." |
| 11 | "Less Is More" compression paper | "Same 'utility over fixed heuristics' argument as ours, applied to compression instead of pruning — corroborating, not something we implement." |
| 12–13 | LLMLingua-2 / LongLLMLingua | "A contrast we call out deliberately: these compress *within* a passage (token-level); we select *whole passages* (chunk-level) — a granularity choice, not something we missed." |
| 14 | PruningRAG | "One of our two closest related systems — differentiated by mechanism: it prunes across multiple sources and uses an external LLM judge; we prune one source by generator-utility and use an internal signal." |
| 15 | HAARAG | "The single closest prior system in overall shape (pre-check + post-check pipeline) — but both its signals are surface embedding similarity, and it auto-regenerates, which we deliberately don't." |
| 16 | RE-RAG | "Independent support for our starting premise — that similarity-ranked retrieval conflates 'topically related' with 'actually useful,' the root problem our whole project responds to." |
| 17 | PruneHal (excluded) | "We checked this — it's KV-cache pruning for multimodal/vision hallucination, a different domain entirely (not text retrieval). Included in our list to show the search was thorough enough to check and reject a near-miss." |

### If asked "why 17 and not exactly 15?"
> "We didn't stop at the minimum — once we mapped out the two technical halves of our project and the papers closest to it, seventeen genuinely relevant papers is what the search actually turned up. We'd rather show the real shape of the literature than pad or artificially trim to a round number."

### If asked "which of these did you implement vs. just cite?"
> "Two — the two base papers. Everything else is either corroborating evidence for a design choice we made, or a related system we explicitly differentiate from. We can point to exactly which paper justifies which specific decision in our pipeline, which is deliberate — we didn't want a literature review that's disconnected from the actual methodology."
