"""
Review 3: Streamlit Interactive UI
Demonstrates Information Gain Pruning (IGP) and Uncertainty Confidence Scoring.
"""

import os
import numpy as np
import pandas as pd
import streamlit as st
from src.pipeline import Pipeline
from src.embedder import get_embeddings_for_chunks

st.set_page_config(
    page_title="IGP-RAG | Review 3 Demo",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling (Bright header for dark/light themes)
st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 800;
        color: #38BDF8;
        margin-bottom: 0.2rem;
        letter-spacing: -0.01em;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #94A3B8;
        margin-bottom: 1.5rem;
    }
    .metric-card {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
    }
    .badge-kept {
        background-color: #DCFCE7;
        color: #166534;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 4px;
        font-size: 0.8rem;
    }
    .badge-pruned {
        background-color: #FEE2E2;
        color: #991B1B;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 4px;
        font-size: 0.8rem;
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
# Helper functions for Stage 1 & Stage 2 Analysis & Visualization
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

def build_plotly_scatter(chunks, embeddings, query_text=None, query_emb=None, retrieved_chunks=None, pruned_chunks=None):
    try:
        import plotly.graph_objects as go
    except ImportError:
        return None

    coords, q_coord = project_embeddings_2d(embeddings, query_emb)
    retrieved_set = set(retrieved_chunks or [])
    pruned_set = set(pruned_chunks or [])
    
    categories = []
    colors = []
    symbols = []
    
    for i, c in enumerate(chunks):
        if c in pruned_set:
            categories.append("Retained by IGP (Stage 4)")
            colors.append("#16A34A")  # Green
            symbols.append("circle")
        elif c in retrieved_set:
            categories.append("Pruned by IGP (Stage 4)")
            colors.append("#DC2626")  # Red
            symbols.append("x")
        else:
            categories.append("Indexed Corpus Chunks (Stage 2)")
            colors.append("#3B82F6")  # Blue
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

    cat_order = ["Indexed Corpus Chunks (Stage 2)", "Retained by IGP (Stage 4)", "Pruned by IGP (Stage 4)"]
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

    # Add Query point if present
    if q_coord is not None and query_text:
        q_preview = query_text[:90] + ("..." if len(query_text) > 90 else "")
        fig.add_trace(go.Scatter(
            x=[q_coord[0, 0]],
            y=[q_coord[0, 1]],
            mode="markers+text",
            text=["⭐ Query"],
            textposition="top center",
            marker=dict(
                size=16,
                color="#F59E0B",
                symbol="star",
                line=dict(width=2, color="#78350F")
            ),
            hovertext=f"<b>Active Query:</b><br><i>{q_preview}</i>",
            hoverinfo="text",
            name="Query Vector (Stage 3)"
        ))

    fig.update_layout(
        title=dict(
            text="2D PCA Semantic Vector Projection",
            font=dict(size=13, color="#38BDF8")
        ),
        xaxis=dict(title="PC1", zeroline=True, gridcolor="#1E293B"),
        yaxis=dict(title="PC2", zeroline=True, gridcolor="#1E293B"),
        template="plotly_dark",
        height=360,
        margin=dict(l=20, r=20, t=40, b=20),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    return fig

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Pipeline Configuration")
    
    st.markdown("### 🎛️ Retrieval & Pruning")
    top_k = st.slider("Retrieved Candidates (Top-k)", min_value=3, max_value=15, value=6, step=1,
                      help="Number of initial candidate chunks retrieved by similarity")
    keep_k = st.slider("Retained After Pruning (Keep-k)", min_value=1, max_value=6, value=2, step=1,
                       help="Number of high-utility chunks kept after Information Gain Pruning")
    use_pruning = st.toggle("Enable IGP Pruning (Novelty)", value=True,
                            help="When OFF, runs baseline naive RAG without utility filtering")
    
    st.markdown("---")
    st.markdown("### 🎯 Confidence Scoring")
    entropy_scale = st.slider("Entropy Normalization Scale", min_value=0.05, max_value=2.0, value=0.3, step=0.05,
                           help="Reference scale used INSIDE the confidence formula to normalize raw entropy into 0-1. "
                                "This is a math parameter, not a standalone pass/fail threshold. Default 0.3 sits near "
                                "Qwen2.5-1.5B's typically observed entropy range (~0.07-0.14) so this component actually "
                                "varies with answer quality instead of pinning near 1.0 for everything.")
    confidence_th = st.slider("Confidence Threshold", min_value=0.0, max_value=1.0, value=0.5, step=0.05,
                               help="The ONLY flagging decision: answer is flagged LOW CONFIDENCE when the single "
                                    "combined score falls below this. There is no principled 'correct' value yet -- "
                                    "it's a placeholder until a real calibration split (docs/ARCHITECTURE.md §3) "
                                    "derives one from labeled correct/incorrect data.")
    
    st.markdown("---")
    st.markdown("### 📚 Knowledge Base Indexing")
    st.caption(f"Currently indexed: **{len(pipeline.chunks)} chunks**")
    
    with st.expander("Add Custom Documents"):
        custom_doc = st.text_area("Paste document text:", height=100)
        if st.button("Index Custom Text", use_container_width=True):
            if custom_doc.strip():
                with st.spinner("Chunking & embedding..."):
                    pipeline.index_documents([custom_doc])
                st.success("Indexed successfully!")
                st.rerun()

# Main Header (Bright styling for dark/light themes)
st.markdown('<div class="main-header">🔬 Uncertainty-Aware Evidence Pruning RAG</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-header">Review 3 Demo: Information Gain Pruning (Paper A) + Internal Hallucination Signal (Paper B proxy)</div>',
    unsafe_allow_html=True
)

# Example questions
sample_questions = [
    "What is Information Gain Pruning and why is it needed?",
    "How does internal signal hallucination detection work without regeneration?",
    "What is the limitation of naive top-k retrieval in RAG?",
]

selected_sample = st.selectbox("💡 Choose a sample research question:", ["(Type custom question below)"] + sample_questions)

default_text = "" if selected_sample == "(Type custom question below)" else selected_sample
question = st.text_input("Ask a question to the RAG system:", value=default_text, placeholder="e.g., How does IGP prune unhelpful passages?")

run_button = st.button("🚀 Run Pipeline", type="primary")

# Execute Pipeline & show spinner BEFORE stage sections
if run_button and question.strip():
    with st.spinner("Executing: Dense Retrieval ➔ Information Gain Pruning ➔ Generation & Scoring..."):
        result = pipeline.run(
            question=question,
            top_k=top_k,
            keep_k=keep_k,
            use_pruning=use_pruning,
            entropy_scale=entropy_scale,
            confidence_threshold=confidence_th
        )
        st.session_state["last_result"] = result
        st.session_state["last_question"] = question

active_result = st.session_state.get("last_result", None)
active_question = st.session_state.get("last_question", None)

st.markdown("---")

# -------------------------------------------------------------------------
# Horizontal Layout for All Pipeline Stages in Order:
# Col 1: Corpus Inspector (Stage 1 & 2)
# Col 2: Evidence Inspection (Stage 3 & 4)
# Col 3: Generation & Uncertainty Flag (Stage 5)
# -------------------------------------------------------------------------
col_stage1_2, col_stage3_4, col_stage5 = st.columns([1.1, 1.0, 1.0], gap="large")

# -------------------------------------------------------------------------
# Column 1: Stage 1 & Stage 2 Corpus Inspector
# -------------------------------------------------------------------------
with col_stage1_2:
    st.subheader("🔍 Stage 1 & 2: Corpus Inspector")
    st.caption("Chunking & Embedding Space")
    
    chunks = pipeline.chunks
    word_counts = [len(c.split()) for c in chunks]
    avg_words = sum(word_counts) / len(word_counts) if word_counts else 0
    
    # Metrics Summary
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Chunks", len(chunks))
    m2.metric("Avg Words", f"{avg_words:.1f}")
    m3.metric("Dim", "384")
    
    tab_stage1, tab_stage2 = st.tabs(["📄 Stage 1: Chunks", "🧮 Stage 2: Embeddings"])
    
    with tab_stage1:
        st.markdown("##### 📑 Segmented Text Chunks")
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
            st.text_area("Chunk Content:", value=chunks[chunk_to_view], height=110, disabled=True)
        st.caption("ℹ️ **Stage 1 (Text Chunking):** Documents are segmented using sliding window token chunking with overlap.")

    with tab_stage2:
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
            pruned_chunks=pruned_chunks
        )
        if fig is not None:
            st.plotly_chart(fig, use_container_width=True)
        else:
            coords, _ = project_embeddings_2d(embeddings)
            df_scatter = pd.DataFrame(coords, columns=["PC1", "PC2"])
            st.scatter_chart(df_scatter, x="PC1", y="PC2")
            
        with st.expander("📊 Embedding Norms & Cosine Similarity"):
            emb_table_data = []
            for i, c in enumerate(chunks):
                match_id, match_sim = top_similar_info[i]
                emb_table_data.append({
                    "ID": f"#{i+1}",
                    "L2 Norm": f"{norms[i]:.3f}",
                    "Nearest": f"#{match_id}",
                    "Max Sim": f"{match_sim:.3f}"
                })
            st.dataframe(pd.DataFrame(emb_table_data), use_container_width=True, hide_index=True)
            st.caption("💡 Vector L2 Norm $\\approx 1.000$ confirms vectors are on unit hypersphere $\\mathbb{S}^{d-1}$. Inner Product = Cosine Similarity.")

# -------------------------------------------------------------------------
# Column 2: Stage 3 & Stage 4 Evidence Inspection
# -------------------------------------------------------------------------
with col_stage3_4:
    st.subheader("📄 Stage 3 & 4: Evidence Inspection")
    if active_result is not None:
        result = active_result
        mode_label = "IGP Treatment (Pruned)" if use_pruning else "Baseline (Unpruned)"
        st.caption(f"Retrieval Mode: **{mode_label}** | Retrieved: {len(result['retrieved'])} | Retained: {len(result['pruned'])}")
        
        for idx, chunk in enumerate(result["retrieved"]):
            is_kept = chunk in result["pruned"]
            score = result["scores"][idx] if idx < len(result["scores"]) else 0.0
            
            badge = "✅ KEPT BY IGP" if is_kept else "❌ PRUNED BY IGP"
            header_text = f"Chunk #{idx + 1} — {badge} ({score:.4f})"
            
            with st.expander(header_text, expanded=is_kept):
                st.write(chunk)
                if use_pruning:
                    st.info(f"**Information Gain (Utility Δ):** `{score:.4f}`")
                else:
                    st.caption(f"Cosine Similarity: `{score:.4f}`")
    else:
        st.info("👈 Enter a question above and click **🚀 Run Pipeline** to execute Stage 3 (Retrieval) & Stage 4 (IGP Pruning).")

# -------------------------------------------------------------------------
# Column 3: Stage 5 Generation & Uncertainty Flag
# -------------------------------------------------------------------------
with col_stage5:
    st.subheader("💬 Stage 5: Generation & Flag")
    if active_result is not None:
        result = active_result
        
        # Answer Box
        st.markdown("**Generated Answer:**")
        st.success(result["answer"])
        
        # Confidence Signal Badge & Combined Score
        st.markdown("**Hallucination Signal Status:**")
        score_pct = result["combined_score"] * 100
        risk_pct = result["hallucination_risk"] * 100
        if result["is_low_confidence"]:
            st.error(f"### {result['flag']}  \n**Combined Score:** `{result['combined_score']:.3f}` ({score_pct:.1f}% confidence | {risk_pct:.1f}% risk)")
        else:
            st.success(f"### {result['flag']}  \n**Combined Score:** `{result['combined_score']:.3f}` ({score_pct:.1f}% confidence | {risk_pct:.1f}% risk)")
            
        # Metrics Breakdown
        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric(
                label="Entropy",
                value=f"{result['entropy']:.3f}",
                help="Diagnostic input to the formula -- not itself a flagging threshold"
            )
        with m2:
            st.metric(
                label="Consistency",
                value=f"{result['consistency']:.3f}",
                help="Diagnostic input to the formula -- not itself a flagging threshold"
            )
        with m3:
            st.metric(
                label="Combined",
                value=f"{result['combined_score']:.3f}",
                delta=f"Threshold {confidence_th}",
                delta_color="normal" if not result["is_low_confidence"] else "inverse"
            )

        with st.expander("🔍 Consistency Details"):
            st.markdown(f"**Primary Sample:** {result['answer']}")
            st.markdown(f"**2nd Sample (Low-Temp):** {result['sample2']}")
            st.caption("Cosine similarity measures semantic preservation between samples.")
            st.markdown("---")
            st.markdown(
                "**Formula:**  \n"
                r"$\text{Score} = 0.5 \times \text{NormEntropyConf} + 0.5 \times \text{Consistency}$  \n"
                f"- Norm Entropy Conf: `{max(0.0, min(1.0, 1.0 - (result['entropy'] / (2.0 * max(entropy_scale, 1e-5))))):.3f}`  \n"
                f"- Semantic Consistency: `{result['consistency']:.3f}`  \n"
                f"- Flagged when combined score < **{confidence_th}** (this is the only decision rule -- "
                "not a separate check on entropy or consistency individually)"
            )
    else:
        st.info("👈 Enter a question above and click **🚀 Run Pipeline** to generate answer & calculate uncertainty signals.")

st.markdown("---")
st.caption("BCSE497J Project Review 3 — VIT Final Year Computer Science Project")
