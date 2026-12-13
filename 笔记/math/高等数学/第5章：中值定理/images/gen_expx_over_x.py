"""Generate y = e^x/x figure for 微分等式和不等式 note — Example 6.17."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scienceplots
import seaborn as sns

# ═══════════════ LAYER 1: SciencePlots Baseline ═══════════════
plt.style.use(['science', 'no-latex'])

# ═══════════════ LAYER 2: Seaborn Fine Control ═══════════════
sns.set_context("paper", font_scale=1.1)
sns.despine(offset=10)

# ═══════════════ Additional rcParams (CJK + vector) ═══════════════
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.fonttype": "none",
    "path.simplify_threshold": 0,
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})

SAVE = "<VAULT>/笔记/math/高等数学/第五章：中值定理/images/"

# ═══════════════ LAYER 3: Palette — Okabe-Ito ═══════════════
PALETTE = ['#E69F00','#56B4E9','#009E73','#F0E442',
           '#0072B2','#D55E00','#CC79A7','#000000']

CURVE   = PALETTE[0]   # #E69F00 orange — main curve
ACCENT  = PALETTE[1]   # #56B4E9 blue — minimum marker
GREEN   = PALETTE[2]   # #009E73 — k=e tangent line
EMPH    = PALETTE[3]   # #F0E442 — k<0 example line
BLUE2   = PALETTE[4]   # #0072B2 — asymptote
PINK    = PALETTE[6]   # #CC79A7 — annotations
GRAY    = "#444444"
LGRAY   = "#999999"
BG      = "white"
GRID_ALPHA = 0.22


def fig_exp_over_x():
    """y = e^x/x with k=e tangent and k<0 example line."""
    fig, ax = plt.subplots(figsize=(7.2, 5.0))

    # ── Branches ──────────────────────────────────────────────
    # Left branch: x < 0
    x_left = np.linspace(-4.5, -0.12, 500)
    y_left = np.exp(x_left) / x_left

    # Right branch: x > 0, two parts — near 0 and far
    x_right_near = np.linspace(0.12, 0.98, 300)
    x_right_far  = np.linspace(1.02, 4.5, 500)
    y_right_near = np.exp(x_right_near) / x_right_near
    y_right_far  = np.exp(x_right_far) / x_right_far

    # Plot branches
    ax.plot(x_left, y_left, color=CURVE, lw=2.0, zorder=4)
    ax.plot(x_right_near, y_right_near, color=CURVE, lw=2.0, zorder=4)
    ax.plot(x_right_far, y_right_far, color=CURVE, lw=2.0, zorder=4)

    # ── Asymptote x=0 ────────────────────────────────────────
    ax.axvline(x=0, color=BLUE2, lw=1.1, ls=(0, (5, 4)), alpha=0.65, zorder=2)
    ax.annotate(r"渐近线 $x=0$", xy=(0, 8.5), fontsize=10,
                color=BLUE2, ha="right", va="bottom",
                xytext=(-18, 10), textcoords="offset points")

    # ── Minimum point (1, e) ─────────────────────────────────
    e_val = np.e
    ax.plot(1, e_val, "o", color=ACCENT, ms=13, mec="white", mew=2.2, zorder=12)
    ax.annotate(r"极小值 $(1,\,e)$", xy=(1, e_val),
                xytext=(32, -34), textcoords="offset points",
                fontsize=11, fontweight="bold", color=ACCENT,
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.3,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.35", fc="white",
                          ec=ACCENT, alpha=0.88))

    # ── Tangent line y = e (k = e case) ──────────────────────
    x_horiz = np.linspace(-4.5, 4.5, 200)
    ax.plot(x_horiz, np.full_like(x_horiz, e_val),
            color=GREEN, lw=1.5, ls="--", alpha=0.85, zorder=5)
    ax.annotate(r"$y=e$（$k=e$，相切）", xy=(2.8, e_val + 0.2),
                fontsize=10.5, color=GREEN, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.3", fc="white",
                          ec=GREEN, alpha=0.85))

    # ── k < 0 example line ───────────────────────────────────
    k_neg = -1.0
    ax.plot(x_horiz, np.full_like(x_horiz, k_neg),
            color=EMPH, lw=1.5, ls="--", alpha=0.85, zorder=5)
    # Mark intersection on left branch (near x where e^x/x = -1 → x ≈ -0.567)
    x_int = -0.567
    ax.plot(x_int, k_neg, "o", color=EMPH, ms=10, mec="white", mew=1.8, zorder=12)
    ax.annotate(r"$y=k<0$（1个交点）", xy=(2.8, k_neg + 0.15),
                fontsize=10.5, color=EMPH, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.3", fc="white",
                          ec=EMPH, alpha=0.85))

    # ── Reference lines at axes ──────────────────────────────
    ax.axhline(y=0, color=LGRAY, lw=0.7, ls="--", alpha=0.45, zorder=1)
    ax.axvline(x=0, color=LGRAY, lw=0.7, ls="--", alpha=0.15, zorder=1)

    # ── Styling ──────────────────────────────────────────────
    ax.set_title(r"$y=\dfrac{e^x}{x}$", fontweight="bold", fontsize=15, pad=14)
    ax.set_xlabel(r"$x$", fontsize=12)
    ax.set_ylabel(r"$y$", fontsize=12)
    ax.set_xlim(-4.8, 4.8)
    ax.set_ylim(-5.5, 11.5)
    ax.grid(True, ls=":", alpha=GRID_ALPHA, zorder=0)

    # Legend (manual proxy)
    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], color=CURVE, lw=2.0, label=r"$y=e^x/x$"),
        Line2D([0], [0], color=GREEN, lw=1.5, ls="--", label=r"$k=e$（相切）"),
        Line2D([0], [0], color=EMPH, lw=1.5, ls="--", label=r"$k<0$（唯一交点）"),
    ]
    ax.legend(handles=legend_handles, frameon=True, loc="upper left",
              fontsize=9.5, edgecolor=LGRAY, fancybox=True)

    fig.tight_layout()
    fig.savefig(SAVE + "expx_over_x.png")
    plt.close(fig)
    print("Saved expx_over_x.png")


if __name__ == "__main__":
    fig_exp_over_x()
    print("Done.")
