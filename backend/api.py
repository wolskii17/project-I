"""
HTTP API for the IGP-RAG pipeline, used by the React frontend in ../frontend.

It adds no logic of its own. Every endpoint calls the same `Pipeline` object that
`cli.py` and the Streamlit `app.py` use, and turns the result into JSON.

Run it from this folder, inside the WSL2 venv:

    python api.py                 # serves http://localhost:8000
    python api.py --port 8001     # another port
    python api.py --no-warmup     # do not load the generator until the first question

Endpoints
    GET  /api/status   is there an index, how many chunks, is the model loaded
    POST /api/ask      JSON {question, use_pruning, top_k, keep_k, use_regen} -> answer,
                       confidence and the evidence list with a kept/pruned mark per chunk
    POST /api/retry    JSON {question, top_k, keep_k, tried_chunks, shown_score} -> the same
                       question answered from keep_k more chunks of IGP's ranking, and whether
                       that beat the score of the answer on screen (the page's manual button)
    POST /api/index    multipart upload of .txt / .pdf / .docx files; REPLACES the index

Why Starlette and not FastAPI: Starlette and uvicorn are already installed (Streamlit
depends on them), so this needs no new package in an environment that has been fragile
(docs/ARCHITECTURE.md section 4.1). FastAPI is a layer on top of Starlette; three
endpoints do not need it.

If ../frontend/dist exists (made by `npm run build`), it is served at / as well, so the
demo needs only this one server. During development the Vite dev server serves the
frontend instead and forwards /api to this server (frontend/vite.config.ts).
"""

import argparse
import os
import threading
import time

import uvicorn
from starlette.applications import Starlette
from starlette.concurrency import run_in_threadpool
from starlette.requests import Request
from starlette.responses import FileResponse, JSONResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles

from src.generator import ENTROPY_WEIGHT, get_generator
from src.loaders import SUPPORTED_EXTENSIONS, extract_text
from src.pipeline import Pipeline

# Same defaults as cli.py and app.py (docs/ARCHITECTURE.md sections 3 and 9).
DEFAULT_TOP_K = 10
DEFAULT_KEEP_K = 3
ENTROPY_SCALE = 3.3
CONFIDENCE_THRESHOLD = 0.85

FRONTEND_DIST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend", "dist")

pipeline = Pipeline()

# There is one GPU with 4 GB of memory. Two questions at once would run out of memory,
# so everything that touches the model or the index takes this lock and requests queue.
gpu_lock = threading.Lock()

model_state = {"loaded": False, "error": None}


def load_model():
    """Loads the generator once. Later calls return immediately (get_generator caches it)."""
    try:
        with gpu_lock:
            get_generator(pipeline.generator_model_name)
        model_state["loaded"] = True
    except Exception as e:  # reported through /api/status so the page can show it
        model_state["error"] = f"{type(e).__name__}: {e}"


def error(message: str, status: int = 400) -> JSONResponse:
    return JSONResponse({"error": message}, status_code=status)


# --------------------------------------------------------------------------------------
# GET /api/status
# --------------------------------------------------------------------------------------
async def status(request: Request) -> JSONResponse:
    return JSONResponse({
        "indexed": pipeline.index is not None and len(pipeline.chunks) > 0,
        "chunks": len(pipeline.chunks),
        "model_loaded": model_state["loaded"],
        "model_error": model_state["error"],
        "model_name": pipeline.generator_model_name,
        "defaults": {
            "top_k": DEFAULT_TOP_K,
            "keep_k": DEFAULT_KEEP_K,
            "confidence_threshold": CONFIDENCE_THRESHOLD,
        },
        "supported_extensions": sorted(SUPPORTED_EXTENSIONS),
    })


# --------------------------------------------------------------------------------------
# POST /api/ask
# --------------------------------------------------------------------------------------
def run_question(question: str, use_pruning: bool, top_k: int, keep_k: int, use_regen: bool) -> dict:
    """Runs one question through the pipeline and reshapes the result for the page."""
    started = time.time()
    with gpu_lock:
        result = pipeline.run(
            question=question,
            top_k=top_k,
            keep_k=keep_k,
            use_pruning=use_pruning,
            entropy_scale=ENTROPY_SCALE,
            confidence_threshold=CONFIDENCE_THRESHOLD,
            use_regen=use_regen,
        )
    model_state["loaded"] = True
    seconds = time.time() - started

    # If a retry ran AND its answer was the one kept, the answer on screen was written from
    # the kept chunks plus the ones the retry added. If the retry lost, the answer on screen
    # is the first one, written from the kept chunks only, so nothing counts as added.
    added = (result.get("regen_added") or []) if result.get("regen_fired") else []

    regen = None
    if result.get("regen_attempted"):
        regen = {
            "accepted": bool(result["regen_fired"]),
            "tried_count": len(result.get("regen_added") or []),
            "initial_answer": result["initial_answer"],
            "initial_score": result["initial_score"],
            "retry_answer": result["regenerated_answer"],
            "retry_score": result["regenerated_score"],
        }
    return to_payload(question, result, use_pruning, added, regen, seconds)


def to_payload(question: str, result: dict, use_pruning: bool, added_chunks: list, regen, seconds: float) -> dict:
    """Turns a pipeline result into what the page shows for one answer."""
    # `retrieved` is every chunk retrieval returned, in similarity order. `pruned` is the
    # subset that went to the generator. `scores` lines up with `retrieved`: the IGP score
    # when pruning is on, the cosine similarity when it is off.
    kept = set(result["pruned"])
    added = set(added_chunks)
    evidence = [
        {
            "rank": i + 1,
            "text": chunk,
            "score": float(result["scores"][i]) if i < len(result["scores"]) else 0.0,
            "kept": chunk in kept,
            "added": chunk in added,
        }
        for i, chunk in enumerate(result["retrieved"])
    ]
    used_chunks = [e["text"] for e in evidence if e["kept"] or e["added"]]

    # The same normalisation generate_with_confidence() applies, repeated here only so the
    # page can show the two parts of the score next to each other.
    entropy_part = max(0.0, min(1.0, 1.0 - result["entropy"] / (2.0 * ENTROPY_SCALE)))

    return {
        "question": question,
        "answer": result["answer"],
        "second_sample": result["sample2"],
        "use_pruning": use_pruning,
        "score_kind": "information_gain" if use_pruning else "similarity",
        "confidence": {
            "score": float(result["combined_score"]),
            "threshold": CONFIDENCE_THRESHOLD,
            "is_low": bool(result["is_low_confidence"]),
            "entropy": float(result["entropy"]),
            "entropy_part": entropy_part,
            "consistency": float(result["consistency"]),
            "entropy_weight": ENTROPY_WEIGHT,
        },
        "evidence": evidence,
        "retrieved_count": len(result["retrieved"]),
        "kept_count": len(result["pruned"]),
        "added_count": len(added),
        "context_words": sum(len(c.split()) for c in used_chunks),
        "regen": regen,
        "seconds": round(seconds, 1),
    }


async def ask(request: Request) -> JSONResponse:
    try:
        body = await request.json()
    except Exception:
        return error("The request body must be JSON.")

    question = str(body.get("question", "")).strip()
    if not question:
        return error("The question is empty.")
    if pipeline.index is None or not pipeline.chunks:
        return error("No documents are indexed yet. Upload some first.", 409)

    try:
        top_k = max(1, min(int(body.get("top_k", DEFAULT_TOP_K)), len(pipeline.chunks)))
        keep_k = max(1, min(int(body.get("keep_k", DEFAULT_KEEP_K)), top_k))
    except (TypeError, ValueError):
        return error("top_k and keep_k must be whole numbers.")
    use_pruning = bool(body.get("use_pruning", True))
    use_regen = bool(body.get("use_regen", False))

    try:
        # pipeline.run() blocks for several seconds, so it runs in a worker thread and the
        # server stays free to answer /api/status meanwhile.
        payload = await run_in_threadpool(run_question, question, use_pruning, top_k, keep_k, use_regen)
    except Exception as e:
        return error(f"The pipeline failed: {type(e).__name__}: {e}", 500)
    return JSONResponse(payload)


# --------------------------------------------------------------------------------------
# POST /api/retry
# --------------------------------------------------------------------------------------
def run_retry(question: str, top_k: int, keep_k: int, tried_chunks: int, shown_score: float) -> dict:
    """The page's "Retry with more evidence" button: answer again from keep_k more chunks
    than the last attempt used, taken in IGP's order. The automatic retry in Pipeline.run()
    does this once; here the person at the screen decides, and can repeat it until every
    retrieved chunk is in the context."""
    n_context = min(tried_chunks + keep_k, top_k)
    started = time.time()
    with gpu_lock:
        result = pipeline.answer_from_top_ranked(
            question=question,
            n_context=n_context,
            top_k=top_k,
            keep_k=keep_k,
            entropy_scale=ENTROPY_SCALE,
            confidence_threshold=CONFIDENCE_THRESHOLD,
        )
    payload = to_payload(question, result, True, result["added"], None, time.time() - started)
    # Same rule as the automatic retry: the new answer replaces the one on screen only if
    # it scores higher.
    payload["retry"] = {
        "chunks": len(result["pruned"]) + len(result["added"]),
        "accepted": result["combined_score"] > shown_score,
    }
    return payload


async def retry(request: Request) -> JSONResponse:
    try:
        body = await request.json()
    except Exception:
        return error("The request body must be JSON.")

    question = str(body.get("question", "")).strip()
    if not question:
        return error("The question is empty.")
    if pipeline.index is None or not pipeline.chunks:
        return error("No documents are indexed yet. Upload some first.", 409)

    try:
        top_k = max(1, min(int(body.get("top_k", DEFAULT_TOP_K)), len(pipeline.chunks)))
        keep_k = max(1, min(int(body.get("keep_k", DEFAULT_KEEP_K)), top_k))
        tried_chunks = int(body["tried_chunks"])
        shown_score = float(body["shown_score"])
    except (KeyError, TypeError, ValueError):
        return error("top_k, keep_k and tried_chunks must be whole numbers, and shown_score a number.")
    if tried_chunks < keep_k:
        return error("tried_chunks cannot be smaller than keep_k.")
    if tried_chunks >= top_k:
        return error("Every retrieved chunk has already been tried.", 409)

    try:
        payload = await run_in_threadpool(run_retry, question, top_k, keep_k, tried_chunks, shown_score)
    except Exception as e:
        return error(f"The pipeline failed: {type(e).__name__}: {e}", 500)
    return JSONResponse(payload)


# --------------------------------------------------------------------------------------
# POST /api/index
# --------------------------------------------------------------------------------------
def index_files(named_files: list[tuple[str, bytes]]) -> dict:
    documents, skipped = [], []
    for name, data in named_files:
        try:
            text = extract_text(data, name)
        except ValueError as e:
            skipped.append({"name": name, "reason": str(e)})
            continue
        if text.strip():
            documents.append(text)
        else:
            skipped.append({"name": name, "reason": "No text could be read from this file."})
    if not documents:
        return {"indexed_files": 0, "chunks": len(pipeline.chunks), "skipped": skipped}
    with gpu_lock:
        # One document per file, same as the Streamlit uploader. A file shorter than the
        # chunk size (250 words) becomes exactly one chunk.
        chunk_count = pipeline.index_documents(documents)
    return {"indexed_files": len(documents), "chunks": chunk_count, "skipped": skipped}


async def index(request: Request) -> JSONResponse:
    form = await request.form(max_files=500)
    uploads = [f for f in form.getlist("files") if hasattr(f, "filename")]
    if not uploads:
        return error("No files were uploaded.")
    named_files = [(f.filename, await f.read()) for f in uploads]
    try:
        payload = await run_in_threadpool(index_files, named_files)
    except Exception as e:
        return error(f"Indexing failed: {type(e).__name__}: {e}", 500)
    if payload["indexed_files"] == 0:
        return JSONResponse({"error": "None of the files could be read.", **payload}, status_code=400)
    return JSONResponse(payload)


# --------------------------------------------------------------------------------------
# The built frontend, if it exists
# --------------------------------------------------------------------------------------
async def frontend_page(request: Request):
    """Serves the built page. A path that is a real file in dist/ (robots.txt) is sent as is;
    any other path gets index.html, and React Router shows the right screen for it."""
    path = request.path_params["path"]
    if path.startswith("api/"):
        return error("No such endpoint.", 404)
    candidate = os.path.realpath(os.path.join(FRONTEND_DIST, path))
    inside_dist = candidate.startswith(os.path.realpath(FRONTEND_DIST) + os.sep)
    if path and inside_dist and os.path.isfile(candidate):
        return FileResponse(candidate)
    return FileResponse(os.path.join(FRONTEND_DIST, "index.html"))


routes = [
    Route("/api/status", status, methods=["GET"]),
    Route("/api/ask", ask, methods=["POST"]),
    Route("/api/retry", retry, methods=["POST"]),
    Route("/api/index", index, methods=["POST"]),
]
if os.path.isfile(os.path.join(FRONTEND_DIST, "index.html")):
    assets_dir = os.path.join(FRONTEND_DIST, "assets")
    if os.path.isdir(assets_dir):
        routes.append(Mount("/assets", StaticFiles(directory=assets_dir)))
    routes.append(Route("/{path:path}", frontend_page, methods=["GET"]))

app = Starlette(routes=routes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="HTTP API for the IGP-RAG pipeline")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-warmup", action="store_true",
                        help="Do not load the generator at startup; the first question loads it.")
    args = parser.parse_args()

    if not args.no_warmup:
        # Loading takes about half a minute. Doing it in the background lets the page open
        # straight away and show "loading model" until /api/status reports it is ready.
        threading.Thread(target=load_model, daemon=True).start()

    uvicorn.run(app, host=args.host, port=args.port)
