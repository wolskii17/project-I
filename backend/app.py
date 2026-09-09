"""
Review 3: Streamlit Interactive UI
Demonstrates Information Gain Pruning (IGP) and Uncertainty Confidence Scoring.
"""

import os
import streamlit as st
from src.pipeline import Pipeline

st.set_page_config(
    page_title="IGP-RAG | Review 3 Demo",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.1rem;
        font-weight: 700;
        color: #1E293B;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #64748B;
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
    st.markdown("### 🎯 Calibration Thresholds")
    entropy_th = st.slider("Entropy Threshold", min_value=0.5, max_value=4.0, value=2.0, step=0.1,
                           help="Predictive entropy higher than this flags high uncertainty")
    consistency_th = st.slider("Consistency Threshold", min_value=0.5, max_value=1.0, value=0.85, step=0.05,
                               help="Cosine similarity between 2 samples lower than this indicates inconsistency")
    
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

# Main Header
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

selected_sample = st.selectbox("💡 Or choose a sample research question:", ["(Type custom question below)"] + sample_questions)

default_text = "" if selected_sample == "(Type custom question below)" else selected_sample
question = st.text_input("Ask a question to the RAG system:", value=default_text, placeholder="e.g., How does IGP prune unhelpful passages?")

run_button = st.button("🚀 Run Pipeline", type="primary")

if run_button and question.strip():
    with st.spinner("Executing: Dense Retrieval ➔ Information Gain Pruning ➔ Generation & Scoring..."):
        result = pipeline.run(
            question=question,
            top_k=top_k,
            keep_k=keep_k,
            use_pruning=use_pruning,
            entropy_threshold=entropy_th,
            consistency_threshold=consistency_th
        )

    st.markdown("---")
    
    # Layout into two columns
    col_left, col_right = st.columns([1.1, 1.0], gap="large")
    
    with col_left:
        st.subheader("📄 Stage 3 & 4: Evidence Inspection")
        mode_label = "IGP Treatment (Pruned)" if use_pruning else "Baseline (Unpruned)"
        st.caption(f"Retrieval Mode: **{mode_label}** | Retrieved: {len(result['retrieved'])} | Retained: {len(result['pruned'])}")
        
        for idx, chunk in enumerate(result["retrieved"]):
            is_kept = chunk in result["pruned"]
            score = result["scores"][idx] if idx < len(result["scores"]) else 0.0
            
            badge = "✅ KEPT BY IGP" if is_kept else "❌ PRUNED BY IGP"
            header_text = f"Chunk #{idx + 1} — {badge} (Score: {score:.4f})"
            
            with st.expander(header_text, expanded=is_kept):
                st.write(chunk)
                if use_pruning:
                    st.info(f"**Information Gain (Utility Δ):** `{score:.4f}`")
                else:
                    st.caption(f"Cosine Similarity: `{score:.4f}`")

    with col_right:
        st.subheader("💬 Stage 5: Generation & Uncertainty Flag")
        
        # Answer Box
        st.markdown("**Generated Answer:**")
        st.success(result["answer"])
        
        # Confidence Signal Badge
        st.markdown("**Hallucination Signal Status:**")
        if result["is_low_confidence"]:
            st.error(f"### {result['flag']}")
        else:
            st.success(f"### {result['flag']}")
            
        # Metrics Breakdown
        m1, m2 = st.columns(2)
        with m1:
            st.metric(
                label="Predictive Token Entropy",
                value=f"{result['entropy']:.3f}",
                delta=f"Threshold: {entropy_th}",
                delta_color="inverse"
            )
        with m2:
            st.metric(
                label="Sample Consistency",
                value=f"{result['consistency']:.3f}",
                delta=f"Threshold: {consistency_th}"
            )
            
        with st.expander("🔍 Consistency Check Comparison"):
            st.markdown(f"**Primary Sample:** {result['answer']}")
            st.markdown(f"**2nd Sample (Low-Temp):** {result['sample2']}")
            st.caption("Cosine similarity measures semantic preservation between samples.")

st.markdown("---")
st.caption("BCSE497J Project Review 3 — VIT Final Year Computer Science Project")
