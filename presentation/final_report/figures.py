"""
Charts and diagrams for the final report, drawn from the saved evaluation runs (no GPU).

    python presentation/final_report/figures.py      # writes presentation/final_report/figures/*.png

The three conditions keep one colour each in every chart (blue, orange, green-aqua: checked
for colour-blind separation), and one hatch each, so the charts still read when the report
is printed in black and white.
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

from data import load, CONDITIONS, ARTICLES, THRESHOLD

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)

COLOUR = {"baseline": "#2a78d6", "sim3": "#eb6834", "pruned": "#1baf7a"}
HATCH = {"baseline": "", "sim3": "///", "pruned": "..."}
LABEL = dict(CONDITIONS)
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#dddcd6"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "axes.titlesize": 10.5,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "figure.dpi": 100, "savefig.dpi": 300,
    "hatch.linewidth": 0.6, "hatch.color": "white",
})


def tidy(ax, grid_axis="y"):
    for side in ("top", "right", "left" if grid_axis == "y" else "bottom"):
        ax.spines[side].set_visible(False)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def bars(ax, values, title, of=None, fmt="{:.0f}", ylim=None):
    """One bar per condition, value on the cap."""
    xs = range(len(CONDITIONS))
    for x, (c, _) in zip(xs, CONDITIONS):
        ax.bar(x, values[c], width=0.5, color=COLOUR[c], hatch=HATCH[c], edgecolor="white", linewidth=0)
        ax.text(x, values[c], fmt.format(values[c]), ha="center", va="bottom", fontsize=10, fontweight="bold")
    ax.set_xticks(list(xs))
    ax.set_xticklabels([LABEL[c].replace(" by ", "\nby ").replace("All 10 ", "All 10\n") for c, _ in CONDITIONS], fontsize=9)
    ax.set_title(title if of is None else f"{title}\n(of {of})", pad=10)
    top = max(values.values())
    ax.set_ylim(ylim if ylim else (0, top * 1.16))
    tidy(ax)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name)


def legend_handles():
    return [plt.Rectangle((0, 0), 1, 1, facecolor=COLOUR[c], hatch=HATCH[c], edgecolor="white", linewidth=0, label=LABEL[c])
            for c, _ in CONDITIONS]


# ------------------------------------------------------------------------------- results
def fig_outcomes(d):
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 3.3))
    bars(axes[0], {c: d["answerable"][c]["correct"] for c, _ in CONDITIONS}, "Answerable questions\nanswered correctly", of=178, ylim=(0, 200))
    bars(axes[1], {c: d["unanswerable"][c]["declined"] for c, _ in CONDITIONS}, "Unanswerable questions\ncorrectly declined", of=110, ylim=(0, 70))
    bars(axes[2], {c: d["overall"][c]["total_wrong"] for c, _ in CONDITIONS}, "Wrong answers\nin total", of=288, ylim=(0, 105))
    fig.tight_layout(w_pad=2.5)
    save(fig, "results_outcomes.png")


def fig_evidence(d):
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.2))
    bars(axes[0], d["evidence"], "Paragraph holding the answer\nis in the context", of=178, ylim=(0, 210))
    bars(axes[1], {c: d["timing"][c]["context_tokens"] for c, _ in CONDITIONS}, "Context given to the\ngenerator (tokens)", ylim=(0, 1150))
    fig.tight_layout(w_pad=3)
    save(fig, "results_evidence_context.png")


def fig_articles(d):
    fig, ax = plt.subplots(figsize=(7.6, 3.4))
    width = 0.24
    for k, (c, _) in enumerate(CONDITIONS):
        xs = [i + (k - 1) * (width + 0.02) for i in range(len(ARTICLES))]
        vals = [d["by_article"][a][c]["total_wrong"] for a, _ in ARTICLES]
        ax.bar(xs, vals, width=width, color=COLOUR[c], hatch=HATCH[c], edgecolor="white", linewidth=0, label=LABEL[c])
        for x, v in zip(xs, vals):
            ax.text(x, v, str(v), ha="center", va="bottom", fontsize=8.5)
    ax.set_xticks(range(len(ARTICLES)))
    ax.set_xticklabels([f"{name}\n({sum(d['article_counts'][a].values())} questions)" for a, name in ARTICLES], fontsize=9)
    ax.set_ylabel("Wrong answers")
    ax.set_ylim(0, 37)
    tidy(ax)
    ax.legend(frameon=False, ncol=3, loc="upper right", fontsize=9, handlelength=1.6)
    save(fig, "results_by_article.png")


def fig_timing(d):
    t = d["timing"]
    fig, ax = plt.subplots(figsize=(7.2, 2.5))
    names = [c for c, _ in CONDITIONS][::-1]
    for y, c in enumerate(names):
        prune = t["prune"] if c == "pruned" else 0.0
        gen = t[c]["seconds"]
        ax.barh(y, prune, height=0.45, color="#6250d6", edgecolor="white", linewidth=1.5, label="Pruning" if y == 0 else None)
        ax.barh(y, gen, left=prune, height=0.45, color="#a9a8a2", edgecolor="white", linewidth=1.5,
                label="Generation and confidence" if y == 0 else None)
        ax.text(prune + gen + 0.12, y, f"{t['retrieve'] + prune + gen:.2f} s", va="center", fontsize=10, fontweight="bold")
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels([LABEL[c] for c in names])
    ax.set_xlabel("Seconds per question (retrieval adds 0.007 s in every case)")
    ax.set_xlim(0, 11.5)
    tidy(ax, grid_axis="x")
    handles, labels = ax.get_legend_handles_labels()
    order = [labels.index("Pruning"), labels.index("Generation and confidence")]
    ax.legend([handles[i] for i in order], [labels[i] for i in order], frameon=False, ncol=2, loc="lower right",
              bbox_to_anchor=(1, 1.0), fontsize=9)
    save(fig, "results_timing.png")


def fig_flags(d):
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.2))
    bars(axes[0], {c: 100 * d["confidence"][c]["flag_rate"] for c, _ in CONDITIONS},
         "Answers flagged Not confident\n(percent of 288)", fmt="{:.0f}%", ylim=(0, 80))
    bars(axes[1], {c: d["confidence"][c]["mean"] for c, _ in CONDITIONS}, "Mean confidence score", fmt="{:.3f}", ylim=(0, 1.0))
    fig.tight_layout(w_pad=3)
    save(fig, "results_confidence.png")


def fig_reliability(d):
    fig, ax = plt.subplots(figsize=(4.6, 4.1))
    ax.plot([0.4, 1], [0.4, 1], color="#a9a8a2", linewidth=1.2, zorder=1, label="Perfect calibration")
    for c, marker in (("baseline", "o"), ("pruned", "s")):
        bins = [b for b in d["confidence"][c]["bins"] if b["n"] >= 9]
        xs, ys = [b["confidence"] for b in bins], [b["accuracy"] for b in bins]
        ax.plot(xs, ys, color=COLOUR[c], linewidth=2, marker=marker, markersize=7.5, markeredgecolor="white",
                markeredgewidth=1.5, label=f"{LABEL[c]} (ECE {d['confidence'][c]['ece']:.3f})", zorder=3)
    ax.set_xlabel("Confidence score (mean of bin)")
    ax.set_ylabel("Share of answers that are correct")
    ax.set_xlim(0.4, 1.0)
    ax.set_ylim(0.3, 1.0)
    tidy(ax)
    ax.legend(frameon=False, loc="upper left", fontsize=9)
    save(fig, "results_reliability.png")


# ------------------------------------------------------------------------------- diagrams
def box(ax, x, y, w, h, text, fill="#eef3fb", edge="#2a78d6", size=9, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", linewidth=1.2,
                                edgecolor=edge, facecolor=fill))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size, fontweight="bold" if bold else "normal")


def arrow(ax, x1, y1, x2, y2, text=None):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color=MUTED, linewidth=1.2))
    if text:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.12, text, ha="center", va="bottom", fontsize=8, color=MUTED)


def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def fig_architecture():
    fig, ax = canvas(9.4, 5.2)
    grey = dict(fill="#f4f4f1", edge="#8a8984")
    ax.text(0.1, 4.95, "Offline: building the knowledge base", fontsize=9.5, fontweight="bold", color=MUTED)
    box(ax, 0.1, 4.0, 1.9, 0.75, "Documents\n(.txt, .pdf, .docx)", **grey)
    box(ax, 2.55, 4.0, 1.9, 0.75, "1. Chunking")
    box(ax, 5.0, 4.0, 1.9, 0.75, "2. Embedding\n(MiniLM, 384-d)")
    box(ax, 7.45, 4.0, 1.85, 0.75, "FAISS index", **grey)
    for x in (2.0, 4.45, 6.9):
        arrow(ax, x, 4.375, x + 0.55, 4.375)

    ax.text(0.1, 3.2, "Online: answering a question", fontsize=9.5, fontweight="bold", color=MUTED)
    box(ax, 0.1, 2.2, 1.3, 0.8, "Question", **grey)
    box(ax, 2.0, 2.2, 1.9, 0.8, "3. Retrieval\ntop 10 by similarity")
    box(ax, 4.75, 2.2, 1.95, 0.8, "4. Information Gain\nPruning: keep 3", fill="#e6f6ef", edge="#1baf7a", bold=True)
    box(ax, 7.55, 2.2, 1.75, 0.8, "5. Generation\n(Qwen2.5-1.5B)")
    arrow(ax, 1.4, 2.6, 2.0, 2.6)
    arrow(ax, 3.9, 2.6, 4.75, 2.6, "10 chunks")
    arrow(ax, 6.7, 2.6, 7.55, 2.6, "3 chunks")
    # the index feeds retrieval: down from the index, across between the two rows, down again
    ax.plot([8.4, 8.4, 3.5], [4.0, 3.55, 3.55], color=MUTED, linewidth=1.2)
    arrow(ax, 3.5, 3.55, 3.5, 3.0)

    box(ax, 7.55, 0.55, 1.75, 0.85, "Confidence score\nentropy + consistency", fill="#e6f6ef", edge="#1baf7a", bold=True, size=7.4)
    box(ax, 4.75, 0.55, 1.95, 0.85, "Answer, labelled\nConfident or\nNot confident", **grey)
    box(ax, 0.9, 0.55, 2.5, 0.85, "Optional retry: add the next\n3 chunks in IGP order", fill="#fff4e8", edge="#eb6834")
    arrow(ax, 8.75, 2.2, 8.75, 1.4)
    arrow(ax, 7.55, 0.975, 6.7, 0.975)
    arrow(ax, 4.75, 0.975, 3.4, 0.975, "if not confident")
    # the retry sends its larger context back to the generator
    ax.plot([2.15, 2.15, 7.95], [1.4, 1.8, 1.8], color="#eb6834", linewidth=1.1, linestyle="dashed")
    ax.annotate("", xy=(7.95, 2.2), xytext=(7.95, 1.8), arrowprops=dict(arrowstyle="-|>", color="#eb6834", linewidth=1.1))
    ax.text(0.1, 0.12, "Baseline for comparison: stage 4 is skipped and all 10 retrieved chunks go to the generator.",
            fontsize=8.5, color=MUTED, style="italic")
    save(fig, "diagram_architecture.png")


def fig_igp_flow():
    fig, ax = canvas(9.4, 3.5)
    grey = dict(fill="#f4f4f1", edge="#8a8984")
    box(ax, 0.1, 2.3, 2.3, 0.9, "Prompt without evidence\nQuestion: q    Answer:", **grey)
    box(ax, 0.1, 0.6, 2.3, 1.2, "Prompt with one chunk\nContext: chunk i\nQuestion: q    Answer:", **grey)
    box(ax, 3.0, 2.3, 2.9, 0.9, "One forward pass\nentropy of next token: H(none)")
    box(ax, 3.0, 0.75, 2.9, 0.9, "One forward pass\nentropy of next token: H(i)")
    box(ax, 6.5, 1.45, 2.8, 1.0, "Information gain of chunk i\nH(none) - H(i)", fill="#e6f6ef", edge="#1baf7a", bold=True)
    arrow(ax, 2.4, 2.75, 3.0, 2.75)
    arrow(ax, 2.4, 1.2, 3.0, 1.2)
    arrow(ax, 5.9, 2.75, 6.8, 2.45)
    arrow(ax, 5.9, 1.2, 6.8, 1.45)
    ax.text(6.1, 0.55, "Repeated for each of the 10 retrieved chunks.\nChunks are ranked by gain; the top 3 are kept.",
            fontsize=8.6, color=MUTED)
    save(fig, "diagram_igp.png")


def fig_confidence_flow():
    fig, ax = canvas(9.4, 3.4)
    grey = dict(fill="#f4f4f1", edge="#8a8984")
    box(ax, 0.1, 2.15, 2.0, 0.95, "Kept chunks\n+ question", **grey)
    box(ax, 2.7, 2.25, 3.1, 0.85, "Entropy of the first answer token, H\n(one forward pass)", size=8.6)
    box(ax, 2.7, 0.8, 3.1, 1.05, "Two answers sampled at\ntemperature 0.3; consistency C =\ncosine similarity of their embeddings", size=8.6)
    box(ax, 6.4, 1.5, 2.9, 1.0, "score = 0.7 (1 - H / 6.6) + 0.3 C", fill="#e6f6ef", edge="#1baf7a", bold=True, size=8.8)
    box(ax, 6.4, 0.25, 2.9, 0.8, "score >= 0.85: Confident\notherwise: Not confident", **grey)
    arrow(ax, 2.1, 2.67, 2.7, 2.67)
    arrow(ax, 1.1, 2.15, 2.7, 1.4)
    arrow(ax, 5.8, 2.67, 6.6, 2.5)
    arrow(ax, 5.8, 1.32, 6.4, 1.75)
    arrow(ax, 7.85, 1.5, 7.85, 1.05)
    save(fig, "diagram_confidence.png")


def fig_retry_flow():
    fig, ax = canvas(9.4, 2.6)
    box(ax, 0.1, 1.2, 2.0, 0.9, "First answer from\nIGP ranks 1 to 3", fill="#f4f4f1", edge="#8a8984")
    box(ax, 2.7, 1.2, 1.9, 0.9, "Not confident?")
    box(ax, 5.3, 1.2, 2.0, 0.9, "Answer again from\nIGP ranks 1 to 6", fill="#fff4e8", edge="#eb6834")
    box(ax, 7.9, 1.2, 1.4, 0.9, "Keep the\nhigher score", fill="#e6f6ef", edge="#1baf7a", bold=True)
    arrow(ax, 2.1, 1.65, 2.7, 1.65)
    arrow(ax, 4.6, 1.65, 5.3, 1.65, "yes")
    arrow(ax, 7.3, 1.65, 7.9, 1.65)
    ax.text(0.1, 0.35, "No new retrieval and no new scoring: the ranking computed during pruning is reused. On the web page the\n"
                       "same step can be repeated by hand (ranks 1 to 9, then all 10) with the \"Retry with more evidence\" button.",
            fontsize=8.6, color=MUTED)
    save(fig, "diagram_retry.png")


if __name__ == "__main__":
    d = load()
    fig_outcomes(d)
    fig_evidence(d)
    fig_articles(d)
    fig_timing(d)
    fig_flags(d)
    fig_reliability(d)
    fig_architecture()
    fig_igp_flow()
    fig_confidence_flow()
    fig_retry_flow()
