"""
One-time setup for the live Review 3 demo.

Reads demo_corpus.txt (the real Kinaxis job description, split into its 3
natural sections, plus the 3 distractor paragraphs used in the interim
eval run behind the Review 3 results slide) and indexes each paragraph as
its own chunk -- same corpus shape as eval_quantitative.py's original
6-chunk run, so live answers should track the numbers already on the slide.

Run once before the demo, from backend/, with the venv active:
    python3 setup_demo_corpus.py

After this, both `python3 cli.py ask "..."` and `streamlit run app.py`
will use this corpus (index is saved to disk), no --file/--sample flag
needed. Re-run this script any time to reset back to this corpus if the
index gets overwritten by something else (e.g. eval_quantitative.py).
"""

from src.pipeline import Pipeline

with open("demo_corpus.txt", "r", encoding="utf-8") as f:
    raw = f.read()

docs = [chunk.strip() for chunk in raw.split("===") if chunk.strip()]

pipeline = Pipeline()
num_chunks = pipeline.index_documents(docs)

print(f"\nIndexed {num_chunks} chunks from demo_corpus.txt:")
for i, d in enumerate(docs, 1):
    print(f"  [{i}] {d[:70]}...")

print("\nReady. Try:")
print('  python3 cli.py ask "What is the full-time CTC salary for the Associate Cloud Engineer role at Kinaxis?" --top-k 6 --keep-k 3')
print('  python3 cli.py ask "What is the full-time CTC salary for the Associate Cloud Engineer role at Kinaxis?" --top-k 6 --keep-k 3 --no-prune')
