"""
CLI Interface for Review 3 Demo
Uses Typer and Rich to interactively test retrieval, evidence pruning, and uncertainty scoring.
"""

import os
import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from src.pipeline import Pipeline
from src.loaders import extract_text_from_path, SUPPORTED_EXTENSIONS

app = typer.Typer(help="IGP-RAG: Information Gain Pruned Retrieval-Augmented Generation CLI")
console = Console()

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

@app.command()
def index(
    doc_path: str = typer.Option(
        None, "--file", "-f",
        help=f"Path to a document to index into FAISS. Supported types: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
    ),
    use_sample: bool = typer.Option(True, "--sample", help="Index the default built-in sample research corpus")
):
    """
    Builds and saves the FAISS index from documents.
    """
    pipeline = Pipeline()
    docs = []
    if doc_path and os.path.exists(doc_path):
        try:
            docs.append(extract_text_from_path(doc_path))
        except ValueError as e:
            console.print(f"[red]{e}[/red]")
            raise typer.Exit(1)
        console.print(f"[green]Loaded document from {doc_path}[/green]")
    elif use_sample:
        docs = DEFAULT_SAMPLE_CORPUS
        console.print("[cyan]Using built-in sample research corpus...[/cyan]")
    else:
        console.print("[red]No documents provided. Use --file or --sample[/red]")
        raise typer.Exit(1)
        
    num_chunks = pipeline.index_documents(docs)
    console.print(f"[bold green]Successfully indexed {num_chunks} chunks into FAISS.[/bold green]")

@app.command()
def ask(
    question: str = typer.Argument(..., help="Question to ask the system"),
    top_k: int = typer.Option(10, "--top-k", "-k", help="Candidate chunks to retrieve initially"),
    keep_k: int = typer.Option(3, "--keep-k", "-m", help="Chunks to retain after IGP pruning"),
    no_prune: bool = typer.Option(False, "--no-prune", help="Run baseline without IGP pruning"),
    entropy_scale: float = typer.Option(
        1.66, "--entropy-scale",
        help="Normalization scale for answer-start entropy inside the confidence formula. Tuned to 1.66 on the news evaluation set."
    ),
    confidence_threshold: float = typer.Option(
        0.67, "--confidence-threshold", "-c",
        help="Flag Not Confident when the combined score falls below this. Set to 0.67 via ROC/Youden's J on the news calibration split."
    ),
    use_regen: bool = typer.Option(
        False, "--regen",
        help="If the answer is flagged Not Confident, retry once by expanding the context with "
             "the next-ranked chunks IGP already scored but pruned out. Requires IGP pruning "
             "(ignored with --no-prune)."
    ),
    use_groundedness: bool = typer.Option(
        False, "--groundedness",
        help="Experimental third confidence component: NLI entailment check between the answer "
             "and the kept context. Switches the combination rule to weakest-link (min) instead "
             "of a 0.5/0.5 average, so a fluent but unsupported claim can't average out to "
             "still-confident."
    )
):
    """
    Queries the RAG pipeline and prints evidence, answer, and confidence calibration.
    """
    pipeline = Pipeline()
    if pipeline.index is None:
        console.print("[yellow]Index not found. Initializing with sample corpus first...[/yellow]")
        pipeline.index_documents(DEFAULT_SAMPLE_CORPUS)

    mode = "BASELINE (Plain Top-k)" if no_prune else "TREATMENT (IGP Pruning)"
    console.print(f"\n[bold magenta]Running Mode:[/bold magenta] {mode}")
    console.print(f"[bold]Question:[/bold] {question}\n")

    with console.status("[bold blue]Executing pipeline (Retrieval -> Pruning -> Generation)..."):
        result = pipeline.run(
            question=question,
            top_k=top_k,
            keep_k=keep_k,
            use_pruning=not no_prune,
            entropy_scale=entropy_scale,
            confidence_threshold=confidence_threshold,
            use_regen=use_regen,
            use_groundedness=use_groundedness
        )

    # 1. Evidence Table
    table = Table(title="Evidence Chunks Analysis", show_lines=True)
    table.add_column("#", style="dim", width=4)
    table.add_column("Status", width=12)
    table.add_column("IGP / Sim Score", width=16)
    table.add_column("Chunk Excerpt", style="white")

    for i, chunk in enumerate(result["retrieved"]):
        is_kept = chunk in result["pruned"]
        if no_prune:
            status = "[bold blue]RETRIEVED[/bold blue]"
        else:
            status = "[bold green]KEPT[/bold green]" if is_kept else "[dim red]PRUNED[/dim red]"
        score_val = f"{result['scores'][i]:.4f}" if i < len(result['scores']) else "N/A"
        excerpt = (chunk[:120] + "...") if len(chunk) > 120 else chunk
        table.add_row(str(i + 1), status, score_val, excerpt)

    console.print(table)

    # 2. Generated Answer Panel
    console.print(Panel(result["answer"], title="[bold green]Generated Answer[/bold green]", expand=False))

    # 3. Uncertainty Calibration Panel
    is_low = result["is_low_confidence"]
    flag_color = "red" if is_low else "green"
    score_pct = result["combined_score"] * 100
    risk_pct = result["hallucination_risk"] * 100
    confidence_body = (
        f"Answer-start Entropy    : [bold]{result['entropy']:.4f}[/bold] (lower = more decisive; diagnostic input, not a threshold itself)\n"
        f"Semantic Consistency    : [bold]{result['consistency']:.4f}[/bold] (diagnostic input, not a threshold itself)\n"
    )
    if result.get("groundedness") is not None:
        confidence_body += f"Groundedness (NLI)      : [bold]{result['groundedness']:.4f}[/bold] (best entailment vs. kept context, diagnostic input)\n"
    confidence_body += (
        f"Combined Confidence     : [bold]{result['combined_score']:.4f}[/bold] vs. threshold [bold]{confidence_threshold}[/bold] ({score_pct:.1f}% confidence | {risk_pct:.1f}% risk)\n"
        f"Signal Flag             : [{flag_color}]{result['flag']}[/{flag_color}]"
    )
    console.print(Panel(confidence_body, title=f"[bold {flag_color}]Confidence Calibration[/bold {flag_color}]", expand=False))

    # 4. Regeneration Loop Panel (only shown when --regen was requested)
    if use_regen:
        if result.get("regen_fired"):
            regen_body = (
                f"Initial answer    : {result['initial_answer']}\n"
                f"Initial score     : [bold]{result['initial_score']:.4f}[/bold] ({result['initial_flag']})\n"
                f"Regenerated answer: {result['answer']}\n"
                f"Regenerated score : [bold green]{result['combined_score']:.4f}[/bold green] (accepted -- improved over initial)"
            )
            console.print(Panel(regen_body, title="[bold cyan]Regeneration Loop -- Retry Accepted[/bold cyan]", expand=False))
        elif result.get("regen_attempted"):
            regen_body = (
                f"Initial score: [bold]{result['regen_original_score']:.4f}[/bold] ({result['regen_original_flag']})\n"
                f"Retry score  : [bold]{result['regenerated_score']:.4f}[/bold] ({result['regenerated_flag']})\n"
                f"Retry did not improve on the original -- original answer retained."
            )
            console.print(Panel(regen_body, title="[bold yellow]Regeneration Loop -- Retry Attempted, Not Accepted[/bold yellow]", expand=False))
        elif is_low:
            console.print(Panel(
                "No retry attempted -- either IGP pruning is off (--no-prune), or there were "
                "no lower-ranked chunks left to expand into.",
                title="[dim]Regeneration Loop -- Not Attempted[/dim]", expand=False
            ))
        else:
            console.print(Panel(
                "Not needed -- confidence was already above threshold.",
                title="[dim]Regeneration Loop -- Not Needed[/dim]", expand=False
            ))

if __name__ == "__main__":
    app()
