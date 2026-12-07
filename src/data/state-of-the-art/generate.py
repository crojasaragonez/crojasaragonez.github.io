"""Render the article figures from the cited source observations."""

from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


OUT = Path(__file__).resolve().parents[3] / "public/images/blog/state-of-the-art"
BG, TEXT, MUTED = "#111827", "#f8fafc", "#c2cde0"
GRID, BLUE, CYAN = "#303e55", "#788eae", "#65dbff"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 13,
    "text.color": TEXT,
    "axes.facecolor": BG,
    "axes.edgecolor": GRID,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "figure.facecolor": BG,
    "grid.color": GRID,
    "svg.fonttype": "none",
    "svg.hashsalt": "state-of-the-art-december-2026",
})


def canvas(title, subtitle):
    fig, ax = plt.subplots(figsize=(6.6, 3.9))
    fig.subplots_adjust(left=.16, right=.95, bottom=.17, top=.75)
    fig.text(.065, .91, title, fontsize=19, weight="bold")
    fig.text(.065, .83, subtitle, fontsize=12, color=MUTED)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0, pad=8)
    ax.set_axisbelow(True)
    ax.grid(axis="y")
    return fig, ax


def save(fig, slug):
    fig.savefig(OUT / f"{slug}.svg", metadata={"Date": None})
    plt.close(fig)


def software_development():
    # Coinbase’s July 2026 engineering post. Q4 2025 is a threshold.
    periods = ["Q1 2025", "Q4 2025", "Jul 2026"]
    shares = [5.7, 50, 100]
    labels = ["5.7%", ">50%", "~100%"]
    fig, ax = canvas("AI writes nearly all new Coinbase code", "Company-reported AI-generated share of merged code")
    ax.bar(periods, shares, width=.56, color=[CYAN, BLUE, CYAN])
    ax.set_ylim(0, 118)
    ax.set_yticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
    for period, share, label in zip(periods, shares, labels, strict=True):
        ax.annotate(label, (period, share), xytext=(0, 8), textcoords="offset points", ha="center")
    save(fig, "software-development")


def math_bounds():
    # Coppersmith and Winograd (1990), Alman et al. (2024), OpenAI (October 2026).
    dates = [date(1990, 3, 1), date(2024, 4, 25), date(2026, 10, 2)]
    bounds = [2.376, 2.371339, 2.25]
    fig, ax = canvas("Fewer operations as matrices grow", "Selected upper bounds on the matrix multiplication exponent")
    ax.plot(dates, bounds, color=CYAN, lw=2, marker="o", ms=6)
    ax.set_ylim(2.22, 2.41)
    ax.set_yticks([2.25, 2.30, 2.35, 2.40])
    ax.set_xlim(date(1987, 1, 1), date(2030, 1, 1))
    years = [1990, 2000, 2010, 2020, 2026]
    ax.set_xticks([date(year, 1, 1) for year in years], [str(year) for year in years])
    for x, y, label in zip(dates, bounds, ["2.376", "2.371339", "2.25"], strict=True):
        ax.annotate(label, (x, y), xytext=(0, 11), textcoords="offset points", ha="center")
    save(fig, "mathematics")


def biology():
    # H01 sample reconstruction, Shapson-Coe et al. (Science, 2024).
    fig, ax = canvas("Inside a cubic millimeter of cortex", "Human temporal cortex · H01 reconstruction")
    fig.subplots_adjust(left=.065, right=.95, bottom=.12, top=.74)
    ax.set(xlim=(0, 6), ylim=(0, 2.7), aspect="equal")
    ax.axis("off")
    front = [(0.4, 0.55), (1.8, 0.55), (1.8, 1.95), (0.4, 1.95)]
    top = [(0.4, 1.95), (1.8, 1.95), (2.37, 2.40), (0.97, 2.40)]
    side = [(1.8, 0.55), (2.37, 1.0), (2.37, 2.40), (1.8, 1.95)]
    for face, color in [(front, "#1b3650"), (top, "#2e5168"), (side, "#234059")]:
        ax.add_patch(Polygon(face, closed=True, facecolor=color, edgecolor=CYAN, linewidth=1.3))
    ax.hlines(.36, .4, 1.8, color=BLUE, linewidth=1)
    ax.vlines([.4, 1.8], .30, .42, color=BLUE, linewidth=1)
    ax.text(1.1, .16, "1 mm", ha="center", color=MUTED, fontsize=12)

    values = [("~150 million", "synapses"), ("~57,000", "cells"), ("1.4 petabytes", "of data")]
    for y, (number, unit) in zip([2.2, 1.4, .6], values, strict=True):
        ax.text(3.05, y, number, va="center", weight="bold", fontsize=17, color=CYAN)
        ax.text(3.05, y - .32, unit, va="center", color=MUTED, fontsize=12)
    save(fig, "biology")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    software_development()
    math_bounds()
    biology()
