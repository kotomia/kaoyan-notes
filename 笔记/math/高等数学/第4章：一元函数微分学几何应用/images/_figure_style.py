"""Shared figure style engine — v4 (clean manual+seaborn, optimized for readability)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# ── 8 curated color schemes (each: [curve, accent, aux, emphasis]) ──
_SCHEMES = [
    {"name": "Classic Blue",     "curve": "#2C6BAA", "accent": "#C44E52", "aux": "#55A868", "emph": "#DD8452"},
    {"name": "Forest",           "curve": "#228833", "accent": "#CC3311", "aux": "#4477AA", "emph": "#EEBB44"},
    {"name": "Berry",            "curve": "#882255", "accent": "#DDCC77", "aux": "#332288", "emph": "#AA4466"},
    {"name": "Ocean",            "curve": "#0077BB", "accent": "#EE7733", "aux": "#33BBEE", "emph": "#009988"},
    {"name": "Sunset",           "curve": "#CC3311", "accent": "#0077BB", "aux": "#EE7733", "emph": "#BBBBBB"},
    {"name": "Teal & Coral",     "curve": "#2C7A7B", "accent": "#E15554", "aux": "#4C9F70", "emph": "#F6AD55"},
    {"name": "Plum & Gold",      "curve": "#6A3D9A", "accent": "#FF7F00", "aux": "#33A02C", "emph": "#E31A1C"},
    {"name": "Slate & Rose",     "curve": "#4A5568", "accent": "#E53E3E", "aux": "#3182CE", "emph": "#D69E2E"},
]

_CYCLE = 0

# ── Base rcParams (readable, not journal-sparse) ──
_BASE = {
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "font.size": 13,
    "axes.titlesize": 15,
    "axes.labelsize": 13,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
    "legend.fontsize": 10.5,
    "figure.dpi": 150,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
    "lines.linewidth": 2.4,
    "lines.markersize": 9,
    "axes.linewidth": 0.9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.major.size": 5,
    "ytick.major.size": 5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
}

GRAY  = "#555555"
LGRAY = "#AAAAAA"


def reset_cycle():
    global _CYCLE
    _CYCLE = 0


def next_style():
    global _CYCLE
    s = _SCHEMES[_CYCLE % len(_SCHEMES)]
    _CYCLE += 1

    plt.rcdefaults()
    plt.rcParams.update(_BASE)

    # Rotate seaborn context for subtle variation
    contexts = ["notebook", "talk", "notebook", "paper"]
    sns.set_context(contexts[_CYCLE % 4], font_scale=1.05)

    return s


def C(scheme, key="curve"):
    return scheme[key]


def style_ax(ax, title, xl=r"$x$", yl=r"$y$"):
    ax.set_title(title, fontweight="bold", pad=14)
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    ax.axhline(y=0, color=LGRAY, lw=0.5, ls="--", alpha=0.35)
    ax.axvline(x=0, color=LGRAY, lw=0.5, ls="--", alpha=0.35)
    ax.grid(True, ls=":", alpha=0.22)


def mark_point(ax, x, y, label, clr, offset=(18, 18)):
    ax.plot(x, y, "o", color=clr, ms=10, mec="white", mew=1.5, zorder=10)
    ax.annotate(label, xy=(x, y), xytext=offset, textcoords="offset points",
                fontsize=10.5, fontweight="bold", color=clr,
                arrowprops=dict(arrowstyle="->", color=clr, lw=1.2,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=clr, alpha=0.90))
