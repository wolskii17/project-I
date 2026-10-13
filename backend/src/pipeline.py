"""
Pipeline Orchestrator for IGP-RAG
Connects all 5 stages: Chunking -> Embedding/Index -> Retrieval -> IGP Pruning -> Generation & Confidence Scoring.
"""

import os
import json
from src.chunker import chunk_text, chunk_documents
from src.embedder import get_embedder, build_index, save_index, load_index
from src.retriever import retrieve
from src.pruner import prune_chunks
from src.generator import get_generator, generate_with_confidence

class Pipeline:
    def __init__(
        self,
        index_file: str = None,
        chunks_file: str = None,
        generator_model_name: str = "Qwen/Qwen2.5-1.5B-Instruct"
    ):
        # Resolve index paths
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        project_root = os.path.dirname(base_dir)
        
        # Check either backend/indexes or project/indexes
        default_idx_dir = os.path.join(project_root, "indexes")
        if not os.path.exists(default_idx_dir):
            default_idx_dir = os.path.join(base_dir, "indexes")
            
        self.index_file = index_file or os.path.join(default_idx_dir, "faiss.index")
        self.chunks_file = chunks_file or os.path.join(default_idx_dir, "chunks.json")
        
        self.generator_model_name = generator_model_name
        self.index = None
        self.chunks = []
        
        # Try loading existing index if present
        if os.path.exists(self.index_file) and os.path.exists(self.chunks_file):
            try:
                self.index, self.chunks = load_index(self.index_file, self.chunks_file)
            except Exception as e:
                print(f"Warning: Could not load index from {self.index_file}: {e}")
                self.index, self.chunks = None, []

    def index_documents(self, documents: list[str], chunk_size: int = 250, overlap: int = 50):
        """
        Chunks and builds FAISS index for raw text documents, saving to disk.
        """
        print(f"Chunking {len(documents)} document(s)...")
        chunks = chunk_documents(documents, chunk_size=chunk_size, overlap=overlap)
        print(f"Generated {len(chunks)} chunks. Building vector index...")
        
        self.index, _ = build_index(chunks)
        self.chunks = chunks
        save_index(self.index, self.chunks, self.index_file, self.chunks_file)
        print(f"Index successfully saved to {self.index_file}")
        return len(chunks)

    def run(
        self,
        question: str,
        top_k: int = 10,
        keep_k: int = 3,
        use_pruning: bool = True,
        entropy_scale: float = 3.3,
        confidence_threshold: float = 0.85,
        use_regen: bool = False,
        use_groundedness: bool = False,
        groundedness_scale: float = 0.1
    ) -> dict:
        """
        Executes the full RAG pipeline for a given query:
        - If use_pruning=True (Treatment): Retrieves top_k, applies IGP scoring to select top keep_k.
        - If use_pruning=False (Baseline): Retrieves top_k and passes all of it to the generator
          unfiltered (naive RAG) -- keep_k has no effect in this mode.
        - If use_regen=True (requires use_pruning=True): if confidence falls below threshold,
          retries once by expanding the context with the next-highest-ranked chunks IGP already
          scored but had pruned out -- no new retrieval, no new scoring pass (docs/ARCHITECTURE.md §8).
        """
        if self.index is None or not self.chunks:
            raise RuntimeError(
                "No documents indexed yet. Please call pipeline.index_documents([...]) "
                "or build the index first."
            )

        # 1. Retrieval — always retrieves top_k. The baseline (use_pruning=False) is naive
        # top-k RAG: every retrieved chunk goes to the generator unfiltered. keep_k only
        # applies when IGP pruning is actually running; it must not silently shrink the
        # baseline's retrieval count too, or the two conditions stop being a fair comparison.
        retrieved_chunks, sim_scores = retrieve(question, self.index, self.chunks, top_k=top_k)
        
        if not retrieved_chunks:
            return {
                "question": question,
                "retrieved": [],
                "pruned": [],
                "scores": [],
                "answer": "No relevant documents found in index.",
                "sample2": "No relevant documents found in index.",
                "entropy": 0.0,
                "consistency": 1.0,
                "combined_score": 0.0,
                "hallucination_risk": 1.0,
                "flag": "Not Confident — no evidence",
                "is_low_confidence": True,
                "confidence_threshold": confidence_threshold,
                "use_pruning": use_pruning,
                "regen_fired": False,
                "regen_attempted": False,
                "regen_added": [],
                "initial_answer": "No relevant documents found in index.",
                "initial_score": 0.0,
                "initial_flag": "Not Confident — no evidence",
                "regenerated_answer": None,
                "regenerated_score": None,
                "regenerated_flag": None,
                "regen_original_score": 0.0,
                "regen_original_flag": "Not Confident — no evidence"
            }

        # 2. Evidence Pruning (Stage 4)
        model, tokenizer = get_generator(self.generator_model_name)
        
        if use_pruning:
            pruned_chunks, scored_records = prune_chunks(
                chunks=retrieved_chunks,
                question=question,
                model=model,
                tokenizer=tokenizer,
                keep_top_k=keep_k,
                # Without this, prune_chunks' own default (10) silently scores only the
                # first 10 retrieved candidates no matter how high top_k is set, so
                # raising top_k above 10 would look like it did nothing.
                max_eval_chunks=len(retrieved_chunks)
            )
            # Create a score map for UI display
            score_map = {r["chunk"]: r["igp_score"] for r in scored_records}
            chunk_scores = [score_map.get(c, 0.0) for c in retrieved_chunks]
            active_context = pruned_chunks
        else:
            pruned_chunks = retrieved_chunks
            chunk_scores = sim_scores
            active_context = pruned_chunks

        # 3. Generation & Confidence Scoring (Stage 5)
        gen_result = generate_with_confidence(
            question=question,
            context_chunks=active_context,
            model=model,
            tokenizer=tokenizer,
            entropy_scale=entropy_scale,
            confidence_threshold=confidence_threshold,
            use_groundedness=use_groundedness,
            groundedness_scale=groundedness_scale
        )

        # --- Confidence-gated regeneration (one retry only) ---
        # Only fires when: (a) use_regen is True, (b) use_pruning is True (there's nothing
        # pruned-out to expand into otherwise), (c) the answer is below threshold.
        # On retry: expands the context with the next keep_k chunks by IGP rank that were
        # already scored during the original pruning pass but fell below the cutoff -- reuses
        # that ranking as-is, no new retrieval and no new scoring pass. This is what keeps the
        # retry mechanistically tied to Paper A's generator-utility scoring instead of being a
        # generic "try again with more stuff" loop (docs/ARCHITECTURE.md §8).
        regen_result = None
        regen_added = []  # the chunks a retry added to the context, for display
        if use_regen and use_pruning and gen_result["is_low_confidence"]:
            remaining_records = scored_records[keep_k:]
            if remaining_records:
                next_batch = [r["chunk"] for r in remaining_records[:keep_k]]
                expanded_context = pruned_chunks + next_batch
                regen_added = next_batch

                regen_result = generate_with_confidence(
                    question=question,
                    context_chunks=expanded_context,
                    model=model,
                    tokenizer=tokenizer,
                    entropy_scale=entropy_scale,
                    confidence_threshold=confidence_threshold,
                    use_groundedness=use_groundedness,
                    groundedness_scale=groundedness_scale
                )

        # Pick the better-scoring result (original beats retry if scores are equal)
        final_result = gen_result
        regen_fired = False
        if regen_result is not None and regen_result["combined_score"] > gen_result["combined_score"]:
            final_result = regen_result
            regen_fired = True

        return {
            "question": question,
            "retrieved": retrieved_chunks,
            "pruned": pruned_chunks,
            "scores": chunk_scores,
            "answer": final_result["answer"],
            "sample2": final_result["sample2"],
            "entropy": final_result["entropy"],
            "answer_entropy": final_result.get("answer_entropy"),
            "token_entropies": final_result.get("token_entropies"),
            "consistency": final_result["consistency"],
            "groundedness": final_result.get("groundedness"),
            "combined_score": final_result["combined_score"],
            "hallucination_risk": final_result["hallucination_risk"],
            "flag": final_result["flag"],
            "is_low_confidence": final_result["is_low_confidence"],
            "confidence_threshold": confidence_threshold,
            "use_pruning": use_pruning,
            "regen_fired": regen_fired,
            "regen_attempted": regen_result is not None,
            # Chunks the retry added on top of `pruned`. The final answer was written from
            # them only if regen_fired is True; otherwise they were tried and set aside.
            "regen_added": regen_added,
            "initial_answer": gen_result["answer"],
            "initial_score": gen_result["combined_score"],
            "initial_flag": gen_result["flag"],
            "regenerated_answer": regen_result["answer"] if regen_result is not None else None,
            "regenerated_score": regen_result["combined_score"] if regen_result is not None else None,
            "regenerated_flag": regen_result["flag"] if regen_result is not None else None,
            "regen_original_score": gen_result["combined_score"],
            "regen_original_flag": gen_result["flag"],
        }

    def answer_from_top_ranked(
        self,
        question: str,
        n_context: int,
        top_k: int = 10,
        keep_k: int = 3,
        entropy_scale: float = 3.3,
        confidence_threshold: float = 0.85
    ) -> dict:
        """
        Answers the question from the first `n_context` chunks of IGP's ranking, instead of
        the first keep_k. Used only by the React page's manual "Retry with more evidence"
        button (api.py, /api/retry); run() above, and so every reported result, does not
        call it.

        It is the same step the automatic retry in run() takes, made repeatable: the retry
        there answers from 2 * keep_k chunks, this answers from however many the caller
        asks for, up to everything retrieved. Retrieval and IGP scoring are repeated here
        because the server keeps nothing between requests; neither involves sampling, so
        the ranking is identical to the one the first answer was pruned with.

        Whether to keep the new answer is the caller's decision. This only generates it.
        """
        if self.index is None or not self.chunks:
            raise RuntimeError("No documents indexed yet.")

        retrieved_chunks, _ = retrieve(question, self.index, self.chunks, top_k=top_k)
        model, tokenizer = get_generator(self.generator_model_name)
        kept_chunks, scored_records = prune_chunks(
            chunks=retrieved_chunks,
            question=question,
            model=model,
            tokenizer=tokenizer,
            keep_top_k=keep_k,
            max_eval_chunks=len(retrieved_chunks)
        )
        ranked = [r["chunk"] for r in scored_records]   # best information gain first
        context = ranked[:max(len(kept_chunks), min(n_context, len(ranked)))]

        gen_result = generate_with_confidence(
            question=question,
            context_chunks=context,
            model=model,
            tokenizer=tokenizer,
            entropy_scale=entropy_scale,
            confidence_threshold=confidence_threshold
        )

        score_map = {r["chunk"]: r["igp_score"] for r in scored_records}
        return {
            "question": question,
            "retrieved": retrieved_chunks,
            "scores": [score_map.get(c, 0.0) for c in retrieved_chunks],
            "pruned": kept_chunks,                       # IGP's first keep_k, as in run()
            "added": context[len(kept_chunks):],         # what this answer used beyond them
            "answer": gen_result["answer"],
            "sample2": gen_result["sample2"],
            "entropy": gen_result["entropy"],
            "consistency": gen_result["consistency"],
            "combined_score": gen_result["combined_score"],
            "flag": gen_result["flag"],
            "is_low_confidence": gen_result["is_low_confidence"],
        }
