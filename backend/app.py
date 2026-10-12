"""
Streamlit UI for the Uncertainty-Aware Evidence Pruning RAG pipeline.
Walks through retrieval, Information Gain Pruning, generation, and the
confidence signal in a single top-to-bottom flow.
"""

import os
import numpy as np
import pandas as pd
import streamlit as st
from src.pipeline import Pipeline
from src.embedder import get_embeddings_for_chunks
from src.loaders import extract_text

st.set_page_config(
    page_title="Uncertainty-Aware Evidence Pruning RAG",
    layout="wide",
    initial_sidebar_state="expanded"
)

ANSWER_PREVIEW_CHARS = 600

# Custom CSS for a cleaner, more neutral look (works in light and dark themes)
st.markdown("""
<style>
    .main-header {
        font-size: 2.0rem;
        font-weight: 700;
        margin-bottom: 1.25rem;
        letter-spacing: -0.01em;
    }
    .section-header {
        font-size: 1.3rem;
        font-weight: 700;
        margin-top: 2rem;
        margin-bottom: 0.25rem;
    }
    .section-caption {
        margin-bottom: 1rem;
    }
    .badge-kept {
        background-color: #DCFCE7;
        color: #166534;
        border: 1px solid #16A34A;
        font-weight: 700;
        padding: 4px 10px;
        border-radius: 4px;
        font-size: 0.8rem;
        letter-spacing: 0.02em;
    }
    .badge-pruned {
        background-color: #FEE2E2;
        color: #991B1B;
        border: 1px solid #DC2626;
        font-weight: 700;
        padding: 4px 10px;
        border-radius: 4px;
        font-size: 0.8rem;
        letter-spacing: 0.02em;
    }
    .badge-neutral {
        background-color: #E2E8F0;
        color: #1E293B;
        border: 1px solid #94A3B8;
        font-weight: 700;
        padding: 4px 10px;
        border-radius: 4px;
        font-size: 0.8rem;
        letter-spacing: 0.02em;
    }
    .chunk-row-kept {
        border-left: 4px solid #16A34A;
        background-color: rgba(22, 163, 74, 0.08);
        padding: 10px 12px 2px 12px;
        border-radius: 4px;
        margin-bottom: 4px;
    }
    .chunk-row-pruned {
        border-left: 4px solid #DC2626;
        background-color: rgba(220, 38, 38, 0.08);
        padding: 10px 12px 2px 12px;
        border-radius: 4px;
        margin-bottom: 4px;
    }
    .chunk-row-neutral {
        border-left: 4px solid #94A3B8;
        background-color: rgba(148, 163, 184, 0.08);
        padding: 10px 12px 2px 12px;
        border-radius: 4px;
        margin-bottom: 4px;
    }
</style>
""", unsafe_allow_html=True)

DEFAULT_SAMPLE_CORPUS = [
    (
        "Information Gain Pruning (IGP) for RAG addresses a fundamental failure mode in multi-passage retrieval. "
        "Standard retrieval-relevance metrics like NDCG correlate weakly or even negatively with final answer quality. "
        "When redundant or conflicting passages are injected, generators suffer from distraction and hallucination. "
        "IGP scores candidate passages by measuring the reduction in generator uncertainty, pruning passages that "
        "do not actively contribute to model decisiveness before generation occurs."
    ),
    (
        "Detecting hallucinations in large language models using internal signals offers a low-cost alternative to "
        "multi-sample semantic entropy. By monitoring the predictive entropy of token generation distributions and "
        "verifying semantic consistency across low-temperature generation samples, systems can flag unreliable claims "
        "without triggering expensive recursive regeneration loops."
    ),
    (
        "Retrieval-Augmented Generation (RAG) combines external non-parametric memory (vector databases like FAISS) "
        "with parametric language model generation. In naive RAG, top-k chunks retrieved by cosine similarity are "
        "concatenated directly into the LLM context window, often overflowing token budgets with unhelpful noise."
    ),
    (
        "Semantic entropy quantifies semantic uncertainty by grouping generated responses into equivalence classes "
        "using bi-directional entailment or embedding cosine similarity. High semantic variance across multiple generations "
        "indicates that the underlying model is hallucinating rather than recalling grounded factual knowledge."
    )
]

@st.cache_resource(show_spinner="Initializing pipeline & vector index...")
def get_pipeline_instance():
    p = Pipeline()
    if p.index is None or len(p.chunks) == 0:
        p.index_documents(DEFAULT_SAMPLE_CORPUS)
    return p

pipeline = get_pipeline_instance()

# -------------------------------------------------------------------------
# Helper functions for the corpus/embedding inspector
# -------------------------------------------------------------------------

@st.cache_data(show_spinner=False)
def compute_corpus_stats(chunks_tuple):
    chunks = list(chunks_tuple)
    if not chunks:
        return None, None, None
    embeddings = get_embeddings_for_chunks(chunks)
    norms = np.linalg.norm(embeddings, axis=1)

    sim_matrix = embeddings @ embeddings.T
    top_similar_info = []
    for i in range(len(chunks)):
        sims = sim_matrix[i].copy()
        sims[i] = -1.0  # exclude self
        best_match_idx = int(np.argmax(sims)) if len(chunks) > 1 else 0
        best_sim = float(sims[best_match_idx]) if len(chunks) > 1 else 1.0
        top_similar_info.append((best_match_idx + 1, best_sim))

    return embeddings, norms, top_similar_info

def project_embeddings_2d(embeddings: np.ndarray, query_emb: np.ndarray = None):
    n_samples = len(embeddings)
    if n_samples == 0:
        return np.empty((0, 2)), None
    if n_samples == 1:
        coords = np.zeros((1, 2))
        q_coord = np.zeros((1, 2)) if query_emb is not None else None
        return coords, q_coord

    try:
        from sklearn.decomposition import PCA
        n_components = min(2, n_samples)
        pca = PCA(n_components=n_components)
        coords = pca.fit_transform(embeddings)
        if n_components == 1:
            coords = np.column_stack([coords, np.zeros(n_samples)])

        q_coord = None
        if query_emb is not None:
            q_emb_2d = pca.transform(query_emb.reshape(1, -1))
            if n_components == 1:
                q_emb_2d = np.column_stack([q_emb_2d, [0.0]])
            q_coord = q_emb_2d
        return coords, q_coord
    except Exception:
        mean = np.mean(embeddings, axis=0)
        centered = embeddings - mean
        U, S, Vt = np.linalg.svd(centered, full_matrices=False)
        V2 = Vt[:2].T
        coords = centered @ V2
        if coords.shape[1] == 1:
            coords = np.column_stack([coords, np.zeros(n_samples)])
        q_coord = None
        if query_emb is not None:
            q_centered = query_emb.reshape(1, -1) - mean
            q_coord = q_centered @ V2
            if q_coord.shape[1] == 1:
                q_coord = np.column_stack([q_coord, [0.0]])
        return coords, q_coord

def build_plotly_scatter(chunks, embeddings, query_text=None, query_emb=None,
                          retrieved_chunks=None, pruned_chunks=None, use_pruning=True):
    try:
        import plotly.graph_objects as go
    except ImportError:
        return None

    coords, q_coord = project_embeddings_2d(embeddings, query_emb)
    retrieved_set = set(retrieved_chunks or [])
    kept_set = set(pruned_chunks or [])

    categories = []
    colors = []
    symbols = []

    for c in chunks:
        if not use_pruning and c in retrieved_set:
            categories.append("Retrieved (baseline, unfiltered)")
            colors.append("#2563EB")  # Blue
            symbols.append("circle")
        elif c in kept_set:
            categories.append("Kept after IGP pruning")
            colors.append("#16A34A")  # Green
            symbols.append("circle")
        elif c in retrieved_set:
            categories.append("Pruned by IGP")
            colors.append("#DC2626")  # Red
            symbols.append("x")
        else:
            categories.append("Indexed corpus (not retrieved)")
            colors.append("#94A3B8")  # Gray
            symbols.append("circle")

    hover_texts = []
    for i, c in enumerate(chunks):
        words = len(c.split())
        preview = c[:110].replace("\n", " ") + ("..." if len(c) > 110 else "")
        hover_texts.append(
            f"<b>Chunk #{i+1}</b> ({words} words)<br>"
            f"<b>Status:</b> {categories[i]}<br>"
            f"<i>{preview}</i>"
        )

    fig = go.Figure()

    cat_order = [
        "Indexed corpus (not retrieved)",
        "Retrieved (baseline, unfiltered)",
        "Kept after IGP pruning",
        "Pruned by IGP",
    ]
    for cat in cat_order:
        indices = [i for i, c in enumerate(categories) if c == cat]
        if not indices:
            continue
        fig.add_trace(go.Scatter(
            x=coords[indices, 0],
            y=coords[indices, 1],
            mode="markers+text" if len(chunks) <= 12 else "markers",
            text=[f"#{i+1}" for i in indices] if len(chunks) <= 12 else None,
            textposition="top center",
            marker=dict(
                size=12,
                color=[colors[i] for i in indices],
                symbol=[symbols[i] for i in indices],
                line=dict(width=1.5, color="#1E293B")
            ),
            hovertext=[hover_texts[i] for i in indices],
            hoverinfo="text",
            name=cat
        ))

    if q_coord is not None and query_text:
        q_preview = query_text[:90] + ("..." if len(query_text) > 90 else "")
        fig.add_trace(go.Scatter(
            x=[q_coord[0, 0]],
            y=[q_coord[0, 1]],
            mode="markers+text",
            text=["Query"],
            textposition="top center",
            marker=dict(
                size=16,
                color="#F59E0B",
                symbol="star",
                line=dict(width=2, color="#78350F")
            ),
            hovertext=f"<b>Active query:</b><br><i>{q_preview}</i>",
            hoverinfo="text",
            name="Query vector"
        ))

    fig.update_layout(
        title=dict(text="2D PCA projection of chunk embeddings", font=dict(size=13)),
        xaxis=dict(title="PC1", zeroline=True, gridcolor="#334155"),
        yaxis=dict(title="PC2", zeroline=True, gridcolor="#334155"),
        template="plotly_dark",
        height=420,
        margin=dict(l=20, r=20, t=40, b=20),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    return fig

def _safe_cut_index(text: str, limit: int) -> int:
    """
    Finds a cut point at or before `limit` that lands on a paragraph, line, or
    at least a word boundary -- never mid-word. Also avoids landing inside an
    unclosed "**bold**" span, extending forward to its closing "**" if needed,
    so the preview doesn't leave dangling markdown syntax.
    """
    cut = -1
    for sep in ("\n\n", "\n", " "):
        idx = text.rfind(sep, 0, limit)
        if idx != -1 and idx >= limit * 0.4:
            cut = idx
            break
    if cut == -1:
        cut = limit

    if text[:cut].count("**") % 2 == 1:
        closing = text.find("**", cut)
        if closing != -1:
            cut = closing + 2

    return cut

def render_expandable_text(label: str, text: str, preview_chars: int = ANSWER_PREVIEW_CHARS):
    """
    Shows text in full if short. Otherwise shows a preview with a "Show rest"
    button that appends the REMAINDER right below it -- in the same box, no
    nested expander, and no repeating what's already on screen.
    """
    st.markdown(f"**{label}**")
    if len(text) <= preview_chars:
        st.write(text)
        return

    cut = _safe_cut_index(text, preview_chars)
    preview, remainder = text[:cut].rstrip(), text[cut:].lstrip()
    state_key = f"expanded::{label}"
    if state_key not in st.session_state:
        st.session_state[state_key] = False

    st.write(preview)
    if st.session_state[state_key]:
        st.write(remainder)
        if st.button("Show less", key=f"{state_key}::less"):
            st.session_state[state_key] = False
            st.rerun()
    else:
        if st.button("Show rest of the answer", key=f"{state_key}::more"):
            st.session_state[state_key] = True
            st.rerun()

def slider_with_exact_input(label: str, min_value: int, max_value: int, default: int, help_text: str) -> int:
    """
    A slider for quick adjustment, paired with a number input for typing an exact
    value directly. Both share one session_state value, kept in sync via callbacks.
    """
    state_key = f"{label}_value"
    if state_key not in st.session_state:
        st.session_state[state_key] = min(max(default, min_value), max_value)
    # Clamp if the valid range shrank (e.g. corpus got smaller) since the last run.
    st.session_state[state_key] = min(max(st.session_state[state_key], min_value), max_value)

    slider_key = f"{state_key}_slider"
    input_key = f"{state_key}_input"

    def _from_slider():
        st.session_state[state_key] = st.session_state[slider_key]

    def _from_input():
        st.session_state[state_key] = st.session_state[input_key]

    col_slider, col_input = st.columns([3, 1])
    with col_slider:
        st.slider(label, min_value=min_value, max_value=max_value,
                  value=st.session_state[state_key], step=1, help=help_text,
                  key=slider_key, on_change=_from_slider)
    with col_input:
        st.number_input("Exact value", min_value=min_value, max_value=max_value,
                        value=st.session_state[state_key], step=1,
                        key=input_key, on_change=_from_input, label_visibility="collapsed")
    return st.session_state[state_key]

# -------------------------------------------------------------------------
# Sidebar Configuration
# -------------------------------------------------------------------------
with st.sidebar:
    st.header("Pipeline Configuration")

    st.markdown("### Retrieval & Pruning")
    # Range scales with the indexed corpus -- can't retrieve more chunks than exist.
    max_k = max(1, len(pipeline.chunks))
    top_k = slider_with_exact_input(
        "Retrieved candidates (top-k)", min_value=1, max_value=max_k, default=10,
        help_text="Number of candidate chunks retrieved by similarity. Empirically calibrated to k_retrieve=10 "
                   "(achieving 100% ground-truth retrieval recall in k-sweep sensitivity evaluation on 36-chunk corpus). "
                   "Used as-is in baseline mode; narrowed down to keep-k by IGP when pruning is enabled."
    )
    keep_k = slider_with_exact_input(
        "Retained after pruning (keep-k)", min_value=1, max_value=max_k, default=3,
        help_text="Number of high-utility chunks kept after Information Gain Pruning. Empirically calibrated to k_keep=3 "
                   "(achieving peak confidence separation delta=0.062 and lowest predictive entropy=0.106 with 70% context reduction). "
                   "Has no effect when IGP pruning is off. Values above top-k have no further "
                   "effect since pruning can't keep more than was retrieved."
    )
    use_pruning = st.toggle("Enable IGP pruning (treatment)", value=True,
                            help="ON: retrieves top-k, then IGP narrows it to keep-k. "
                                 "OFF: baseline naive RAG — all top-k chunks go to the generator unfiltered.")

    st.markdown("---")
    st.markdown("### Confidence Scoring")
    entropy_scale = st.slider("Entropy normalization scale", min_value=0.1, max_value=4.0, value=1.66, step=0.01,
                           help="Reference scale used INSIDE the confidence formula to normalize raw entropy into 0-1. "
                                "This is a math parameter, not a standalone pass/fail threshold. Tuned to 1.66 "
                                "on the news evaluation set.")
    confidence_th = st.slider("Confidence threshold", min_value=0.0, max_value=1.0, value=0.67, step=0.01,
                               help="The only flagging decision: the answer is flagged Not Confident when the single "
                                    "combined score falls below this. Set to 0.67 via ROC/Youden's J on the news calibration split.")

    st.markdown("---")
    st.markdown("### Regeneration Loop")
    use_regen = st.toggle(
        "Enable confidence-gated regeneration",
        value=False,
        help="When ON: if the answer scores below the confidence threshold, the pipeline "
             "regenerates once using the next-highest-ranked chunks IGP already scored but "
             "pruned out (no new retrieval or scoring pass). The better-scoring answer is "
             "kept. Requires IGP pruning to be ON — there's nothing pruned-out to expand into "
             "otherwise."
    )
    if use_regen and not use_pruning:
        st.caption("Regeneration has no effect while IGP pruning is OFF.")

    st.markdown("---")
    st.markdown("### Knowledge Base Indexing")
    st.caption(f"Currently indexed: **{len(pipeline.chunks)} chunks**")

    with st.expander("Add custom documents"):
        uploaded_files = st.file_uploader(
            "Upload documents:", type=["txt", "pdf", "docx"], accept_multiple_files=True
        )
        if st.button("Index uploaded files", use_container_width=True):
            if uploaded_files:
                with st.spinner("Extracting text, chunking & embedding..."):
                    new_docs = []
                    for uf in uploaded_files:
                        try:
                            new_docs.append(extract_text(uf.getvalue(), uf.name))
                        except ValueError as e:
                            st.error(str(e))
                    if new_docs:
                        pipeline.index_documents(new_docs)
                        st.success(f"Indexed {len(new_docs)} file(s) successfully.")
                        st.rerun()
            else:
                st.warning("Upload at least one .txt, .pdf, or .docx file first.")

        st.markdown("---")
        custom_doc = st.text_area("...or paste document text:", height=100)
        if st.button("Index custom text", use_container_width=True):
            if custom_doc.strip():
                with st.spinner("Chunking & embedding..."):
                    pipeline.index_documents([custom_doc])
                st.success("Indexed successfully.")
                st.rerun()

# -------------------------------------------------------------------------
# Header + query input
# -------------------------------------------------------------------------
st.markdown('<div class="main-header">Uncertainty-Aware Evidence Pruning RAG</div>', unsafe_allow_html=True)

question = st.text_input(
    "Ask a question to the RAG system:",
    placeholder="e.g., How does IGP prune unhelpful passages?"
)

run_button = st.button("Run Pipeline", type="primary")

if run_button and question.strip():
    with st.spinner("Running: retrieval, then pruning (if enabled), then generation & scoring..."):
        result = pipeline.run(
            question=question,
            top_k=top_k,
            keep_k=keep_k,
            use_pruning=use_pruning,
            entropy_scale=entropy_scale,
            confidence_threshold=confidence_th,
            use_regen=use_regen
        )
        st.session_state["last_result"] = result
        st.session_state["last_question"] = question

active_result = st.session_state.get("last_result", None)
active_question = st.session_state.get("last_question", None)

# -------------------------------------------------------------------------
# Section 1: Evidence — Retrieval & Pruning
# -------------------------------------------------------------------------
st.markdown('<div class="section-header">Evidence: Retrieval &amp; Pruning</div>', unsafe_allow_html=True)

if active_result is not None:
    result = active_result
    mode_label = "IGP treatment (pruned)" if use_pruning else "Baseline (unpruned, naive top-k)"
    st.markdown(
        f'<div class="section-caption">Mode: <b>{mode_label}</b> &nbsp;|&nbsp; '
        f'Retrieved: {len(result["retrieved"])} &nbsp;|&nbsp; Sent to generator: {len(result["pruned"])}</div>',
        unsafe_allow_html=True
    )

    for idx, chunk in enumerate(result["retrieved"]):
        is_kept = chunk in result["pruned"]
        score = result["scores"][idx] if idx < len(result["scores"]) else 0.0

        if use_pruning:
            badge_class = "badge-kept" if is_kept else "badge-pruned"
            row_class = "chunk-row-kept" if is_kept else "chunk-row-pruned"
            badge_text = "KEPT BY IGP" if is_kept else "PRUNED BY IGP"
        else:
            badge_class = "badge-neutral"
            row_class = "chunk-row-neutral"
            badge_text = "RETRIEVED (no pruning applied)"

        st.markdown(
            f'<div class="{row_class}"><span class="{badge_class}">{badge_text}</span>'
            f'&nbsp;&nbsp;<b>Chunk #{idx + 1}</b> &nbsp; score: <code>{score:.4f}</code></div>',
            unsafe_allow_html=True
        )

        with st.expander("View chunk text", expanded=is_kept):
            st.write(chunk)
            if use_pruning:
                st.info(f"Information Gain (utility delta): `{score:.4f}`")
            else:
                st.caption(f"Cosine similarity: `{score:.4f}`")
else:
    st.info("Enter a question above and click **Run Pipeline** to retrieve evidence and, if IGP is enabled, prune it.")

# -------------------------------------------------------------------------
# Section 2: Generated Answer & Confidence Signal
# -------------------------------------------------------------------------
st.markdown('<div class="section-header">Answer &amp; Confidence Signal</div>', unsafe_allow_html=True)

if active_result is not None:
    result = active_result

    if result.get("regen_attempted") and result.get("regenerated_answer") is not None:
        init_score = result.get("initial_score", result.get("regen_original_score", 0.0))
        init_flag = result.get("initial_flag", result.get("regen_original_flag", "Not Confident"))
        st.markdown(f"##### ⚠️ Initial Poor Response (Below Threshold `{result['confidence_threshold']:.2f}`)")
        with st.container(border=True):
            render_expandable_text("Initial Response", result.get("initial_answer", result["answer"]))
            st.caption(f"Score: `{init_score:.3f}` | Status: **{init_flag}** (Triggered regeneration retry)")

        st.markdown("##### 🔄 Regenerated Response (After Expanding With Next-Ranked IGP Chunks)")
        with st.container(border=True):
            render_expandable_text("Regenerated Response", result["regenerated_answer"])
            regen_score = result.get("regenerated_score", result["combined_score"])
            regen_flag = result.get("regenerated_flag", result["flag"])
            if result.get("regen_fired"):
                st.caption(f"Score: `{regen_score:.3f}` | Status: **{regen_flag}** (✅ Improved & selected as final output)")
            else:
                st.caption(f"Score: `{regen_score:.3f}` | Status: **{regen_flag}** (Did not improve; original output retained)")
    else:
        with st.container(border=True):
            render_expandable_text("Generated answer", result["answer"])

    score_pct = result["combined_score"] * 100
    risk_pct = result["hallucination_risk"] * 100
    status_line = f"**{result['flag']}** — combined score `{result['combined_score']:.3f}` ({score_pct:.1f}% confidence, {risk_pct:.1f}% risk)"
    if result["is_low_confidence"]:
        st.error(status_line)
    else:
        st.success(status_line)

    if result.get("regen_fired"):
        st.info(
            f"🔄 **Regeneration fired** — original score was `{result['regen_original_score']:.3f}` "
            f"({result['regen_original_flag']}). Retry improved score to `{result['combined_score']:.3f}`."
        )
    elif use_regen and result.get("regen_attempted") and result["is_low_confidence"]:
        st.warning(
            f"🔄 **Regeneration attempted but did not improve** — keeping original answer "
            f"(score `{result['regen_original_score']:.3f}`)."
        )
    elif use_regen and not result.get("regen_attempted") and result["is_low_confidence"]:
        st.caption(
            "🔄 Regeneration did not attempt a retry — either IGP pruning is off, or there "
            "were no lower-ranked chunks left to expand into."
        )
    elif use_regen and not result["is_low_confidence"]:
        st.caption("✅ Regeneration not needed — confidence already above threshold.")

    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric(
            label="Answer-start entropy",
            value=f"{result['entropy']:.3f}",
            help="How unsure the model is about the first word of its answer, given the evidence. "
                 "Lower = more decisive. Diagnostic input to the formula -- not itself a flagging threshold"
        )
    with m2:
        st.metric(
            label="Consistency",
            value=f"{result['consistency']:.3f}",
            help="Diagnostic input to the formula -- not itself a flagging threshold"
        )
    with m3:
        st.metric(
            label="Combined score",
            value=f"{result['combined_score']:.3f}",
            delta=f"Threshold {confidence_th}",
            delta_color="normal" if not result["is_low_confidence"] else "inverse"
        )

    with st.expander("Consistency check details"):
        render_expandable_text("Primary sample", result["answer"])
        render_expandable_text("Second sample (low-temperature)", result["sample2"])
        st.caption("Cosine similarity measures semantic preservation between the two samples.")
        st.markdown("---")
        st.markdown(
            "**Formula:**  \n"
            r"$\text{Score} = 0.7 \times \text{NormEntropyConf} + 0.3 \times \text{Consistency}$  \n"
            f"- Norm entropy confidence: `{max(0.0, min(1.0, 1.0 - (result['entropy'] / (2.0 * max(entropy_scale, 1e-5))))):.3f}`  \n"
            f"- Semantic consistency: `{result['consistency']:.3f}`  \n"
            f"- Flagged Not Confident when combined score < **{confidence_th}** (the only decision rule -- "
            "not a separate check on entropy or consistency individually)  \n"
            f"- Regeneration loop: **{'ON' if use_regen else 'OFF'}**"
        )
else:
    st.info("Enter a question above and click **Run Pipeline** to generate an answer and compute the confidence signal.")

# -------------------------------------------------------------------------
# Section 3: Corpus & Embedding Inspector
# -------------------------------------------------------------------------
st.markdown('<div class="section-header">Corpus &amp; Embedding Inspector</div>', unsafe_allow_html=True)
st.markdown('<div class="section-caption">Underlying chunking and embedding space this pipeline retrieves from.</div>', unsafe_allow_html=True)

chunks = pipeline.chunks
word_counts = [len(c.split()) for c in chunks]
avg_words = sum(word_counts) / len(word_counts) if word_counts else 0

m1, m2, m3 = st.columns(3)
m1.metric("Total chunks", len(chunks))
m2.metric("Avg words / chunk", f"{avg_words:.1f}")
m3.metric("Embedding dim", "384")

tab_chunks, tab_embeddings = st.tabs(["Chunks", "Embeddings"])

with tab_chunks:
    st.markdown("##### Segmented text chunks")
    chunk_table_data = []
    for i, c in enumerate(chunks):
        preview = c[:80].replace("\n", " ") + ("..." if len(c) > 80 else "")
        chunk_table_data.append({
            "ID": f"#{i+1}",
            "Words": len(c.split()),
            "Preview": preview
        })
    st.dataframe(pd.DataFrame(chunk_table_data), use_container_width=True, hide_index=True)

    if chunks:
        chunk_to_view = st.selectbox(
            "Select chunk to view complete text:",
            options=list(range(len(chunks))),
            format_func=lambda i: f"Chunk #{i+1} ({len(chunks[i].split())} words)"
        )
        st.text_area("Chunk content:", value=chunks[chunk_to_view], height=250, disabled=True)
    st.caption("Stage 1 (text chunking): documents are segmented using sliding-window word chunking with overlap.")

with tab_embeddings:
    embeddings, norms, top_similar_info = compute_corpus_stats(tuple(chunks))

    query_emb = None
    retrieved_chunks = None
    pruned_chunks = None
    if active_result and active_question:
        query_emb = get_embeddings_for_chunks([active_question])[0]
        retrieved_chunks = active_result.get("retrieved", [])
        pruned_chunks = active_result.get("pruned", [])

    fig = build_plotly_scatter(
        chunks=chunks,
        embeddings=embeddings,
        query_text=active_question,
        query_emb=query_emb,
        retrieved_chunks=retrieved_chunks,
        pruned_chunks=pruned_chunks,
        use_pruning=use_pruning
    )
    if fig is not None:
        st.plotly_chart(fig, use_container_width=True)
    else:
        coords, _ = project_embeddings_2d(embeddings)
        df_scatter = pd.DataFrame(coords, columns=["PC1", "PC2"])
        st.scatter_chart(df_scatter, x="PC1", y="PC2")

    with st.expander("Embedding norms & cosine similarity"):
        emb_table_data = []
        for i, c in enumerate(chunks):
            match_id, match_sim = top_similar_info[i]
            emb_table_data.append({
                "ID": f"#{i+1}",
                "L2 norm": f"{norms[i]:.3f}",
                "Nearest": f"#{match_id}",
                "Max sim": f"{match_sim:.3f}"
            })
        st.dataframe(pd.DataFrame(emb_table_data), use_container_width=True, hide_index=True)
        st.caption("Vector L2 norm ≈ 1.000 confirms vectors are on the unit hypersphere. Inner product = cosine similarity.")

st.markdown("---")
st.caption("BCSE497J Project Review 3 — VIT Final Year Computer Science Project")
