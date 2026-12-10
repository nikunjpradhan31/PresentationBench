"""Generate presentation figures from the saved pilot reports (requires Matplotlib)."""

import argparse
import json
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ("UG10", "UG30", "GRAD10", "GRAD30", "RES10", "RES30")
PAPERS = {
    "graph-coloring": "Graph coloring",
    "priority-load-balancing": "Priority load balancing",
    "intent-os-kernel": "IntentOS kernel",
    "sha256-preimages": "SHA-256 preimages",
    "verified-quantum-programs": "Verified quantum programs",
}
PAPER = "#F7F7F0"
INK = "#142E2C"
GREEN = "#00785E"


def read_scores(results):
    scores = {}
    for paper in PAPERS:
        for profile in PROFILES:
            deck = f"{paper}-{profile}"
            report = json.loads((results / profile / f"{deck}.report.json").read_text())
            if (report["deck_id"], report["profile_id"]) != (deck, profile):
                raise ValueError(f"Unexpected deck or profile in report for {deck}")
            scores[paper, profile] = report["scorecard"]
    return scores


def plot_heatmaps(scores, panels, path):
    fig, axes = plt.subplots(1, len(panels), figsize=(13, 4.35), squeeze=False)
    palette = LinearSegmentedColormap.from_list("grounding", ["#EFF4EC", "#A8D6C6", "#006B55"])
    for ax, (metric, title) in zip(axes[0], panels):
        grid = [[100 * scores[p, v][metric] for v in PROFILES] for p in PAPERS]
        image = ax.imshow(grid, cmap=palette, vmin=0, vmax=100, aspect="auto")
        ax.set_title(title, loc="left", fontweight="bold", pad=10)
        ax.set_xticks(range(len(PROFILES)), PROFILES)
        ax.set_yticks(range(len(PAPERS)), list(PAPERS.values()) if ax == axes[0, 0] else [])
        ax.set_xlabel("Intended profile")
        ax.tick_params(length=0, pad=7)
        for row, values in enumerate(grid):
            for col, value in enumerate(values):
                ax.text(col, row, f"{value:.1f}", ha="center", va="center",
                        color="white" if value >= 68 else INK, fontweight="bold",
                        fontsize=10 if len(panels) == 2 else 13)
        for spine in ax.spines.values():
            spine.set_visible(False)
    axes[0, 0].set_ylabel("Source paper")
    fig.subplots_adjust(left=.205, right=.91, bottom=.18, top=.89, wspace=.12)
    colorbar = fig.colorbar(image, cax=fig.add_axes([.93, .18, .012, .71]),
                           ticks=[0, 25, 50, 75, 100])
    colorbar.ax.tick_params(labelsize=10, length=0)
    fig.savefig(path, dpi=170, facecolor=PAPER)
    plt.close(fig)


def plot_tradeoff(scores, path):
    fig, ax = plt.subplots(figsize=(9, 4.45), layout="constrained")
    for label, (short, long), color in zip(
        ("Undergrad", "Graduate", "Researcher"),
        zip(PROFILES[::2], PROFILES[1::2]),
        (GREEN, "#27517E", "#A34F33"),
    ):
        def metric(profile, key):
            return mean(scores[p, profile][key] for p in PAPERS)

        x = [100 * metric(p, "iwcc") for p in (short, long)]
        y = [metric(p, "weighted_claim_efficiency") for p in (short, long)]
        ax.annotate("", (x[1], y[1]), (x[0], y[0]),
                    arrowprops={"arrowstyle": "->", "color": color, "lw": 2})
        ax.scatter(x, y, c=color, s=45, zorder=3, label=label)
        ax.annotate(short, (x[0], y[0]), xytext=(0, 8), textcoords="offset points",
                    ha="center", color=color, fontweight="bold")
        offset = 8 if long == "GRAD30" else -14
        ax.annotate(long, (x[1], y[1]), xytext=(7, offset), textcoords="offset points",
                    color=color, fontweight="bold")
    ax.set(xlim=(25, 81), ylim=(1.0, 3.0), xlabel="Mean weighted claim coverage (0–100)",
           ylabel="Mean weighted claim points per slide")
    ax.grid(alpha=.25)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper right", frameon=False, fontsize=10)
    fig.savefig(path, dpi=170, facecolor=PAPER)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=ROOT / "results")
    parser.add_argument("--output", type=Path, default=ROOT / "output" / "benchmark-graphs")
    args = parser.parse_args()
    scores = read_scores(args.results)
    args.output.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 11, "text.color": INK, "axes.labelcolor": INK,
                         "axes.facecolor": PAPER, "xtick.color": INK, "ytick.color": INK})
    plot_heatmaps(scores, [("iwcc", "Weighted claim coverage (0–100)")],
                  args.output / "pilot-coverage.png")
    plot_heatmaps(scores, [("eg", "Evidence grounding"), ("ca_deck", "Deck answerability")],
                  args.output / "pilot-evidence-answerability.png")
    plot_tradeoff(scores, args.output / "pilot-coverage-efficiency.png")


if __name__ == "__main__":
    main()
