"""Generate Fermat lemma geometric-intuition figure.

Two-panel: (a) differentiable max → horizontal tangent, with contradiction
annotations; (b) y=x^3 counterexample: horizontal tangent but no extremum.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scienceplots
import seaborn as sns

# ═══════════════ LAYER 1: SciencePlots Baseline ═══════════════
plt.style.use(['science', 'no-latex'])

# ═══════════════ LAYER 2: Seaborn Fine Control ═══════════════
sns.set_context("paper", font_scale=1.15)
sns.despine(offset=10)

# ═══════════════ Additional rcParams (CJK + vector) ═══════════════
# IMPORTANT: SciencePlots sets font.family='serif' with STIXGeneral (no CJK).
# Override to sans-serif with CJK-capable fonts.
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
    "savefig.pad_inches": 0.12,
})

SAVE = "<VAULT>/笔记/math/高等数学/第四章：一元函数微分学几何应用/images/"

# ═══════════════ Palette: Okabe-Ito ═══════════════
P = ['#E69F00','#56B4E9','#009E73','#F0E442',
     '#0072B2','#D55E00','#CC79A7','#000000']

CURVE   = P[0]   # function curve
DOT     = P[5]   # extremum dot
TAN     = P[1]   # tangent line
NEG     = P[5]   # negative-slope tangent (contradiction)
POS     = P[2]   # positive-slope tangent (contradiction)
GRAY    = "#555555"
LGRAY   = "#AAAAAA"
ANNOTE  = "#333333"


def add_panel(ax, label):
    ax.text(0.02, 0.96, label, transform=ax.transAxes,
            fontsize=13, fontweight="bold", va="top", ha="left",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))


def clean_ax(ax):
    ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.45)
    ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.45)
    ax.grid(True, ls=":", alpha=0.18)


# ═══════════════ Panel (a): differentiable max → horizontal tangent ═══════════════

def fig_fermat_max():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.2))

    # ── Panel (a): maximum with horizontal tangent ──
    x0 = 1.0
    x = np.linspace(-0.8, 2.8, 400)
    # f(x) = -(x - x0)^2 + 2.5  → max at x0
    f = -(x - x0)**2 + 2.5
    ax1.plot(x, f, color=CURVE, lw=2.2, zorder=3, label=r"$y=f(x)$")

    # Mark the max point
    ax1.plot(x0, 2.5, "o", color=DOT, ms=11, mec="white", mew=1.5, zorder=10)
    ax1.annotate(r"$(x_0,f(x_0))$", xy=(x0, 2.5), xytext=(x0 + 0.55, 2.72),
                 fontsize=11, fontweight="bold", color=DOT,
                 arrowprops=dict(arrowstyle="->", color=DOT, lw=1.2,
                                 connectionstyle="arc3,rad=0.2"),
                 bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=DOT, alpha=0.9))

    # Horizontal tangent
    tan_x = np.linspace(x0 - 0.7, x0 + 0.7, 2)
    ax1.plot(tan_x, [2.5, 2.5], color=TAN, lw=2.8, ls="-", zorder=4, alpha=0.85)
    ax1.annotate(r"切线水平：$f'(x_0)=0$", xy=(x0 - 0.3, 2.52),
                 fontsize=10, fontweight="bold", color=TAN,
                 bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=TAN, alpha=0.88))

    # --- Visualizing contradiction: positive slope tangent ---
    # Draw an imaginary tangent with positive slope through the max point
    pos_x = np.linspace(x0 - 0.45, x0 + 0.55, 2)
    pos_y = 2.5 + 0.55 * (pos_x - x0)
    ax1.plot(pos_x, pos_y, color=POS, lw=1.6, ls="--", alpha=0.55, zorder=2)
    # Arrow showing function would exceed max on the right
    ax1.annotate("", xy=(x0 + 0.68, 2.5 + 0.55 * 0.68), xytext=(x0 + 0.58, 2.5 + 0.55 * 0.58),
                 arrowprops=dict(arrowstyle="->", color=POS, lw=2.4))
    ax1.text(x0 + 0.80, 2.65, "若 $f'(x_0)>0$\n右侧 $f(x)>f(x_0)$\n矛盾！",
             fontsize=8.5, color=POS, fontstyle="italic", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.3", fc="#fff5f5", ec=POS, alpha=0.85))

    # --- Visualizing contradiction: negative slope tangent ---
    neg_x = np.linspace(x0 - 0.55, x0 + 0.45, 2)
    neg_y = 2.5 - 0.55 * (neg_x - x0)
    ax1.plot(neg_x, neg_y, color=NEG, lw=1.6, ls="--", alpha=0.55, zorder=2)
    ax1.annotate("", xy=(x0 - 0.68, 2.5 - 0.55 * (-0.68)), xytext=(x0 - 0.58, 2.5 - 0.55 * (-0.58)),
                 arrowprops=dict(arrowstyle="->", color=NEG, lw=2.4))
    ax1.text(x0 - 1.95, 2.00, "若 $f'(x_0)<0$\n左侧 $f(x)>f(x_0)$\n矛盾！",
             fontsize=8.5, color=NEG, fontstyle="italic", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.3", fc="#fff5f5", ec=NEG, alpha=0.85))

    # Visual hint: shade the "valley" neighborhood
    ax1.axvspan(x0 - 0.55, x0 + 0.55, alpha=0.04, color=CURVE, zorder=0)
    ax1.annotate(r"$\mathring{U}(x_0,\delta)$", xy=(x0, 0.65), fontsize=9.5,
                 color=GRAY, ha="center", fontstyle="italic")

    ax1.set_xlim(-1.0, 3.1)
    ax1.set_ylim(-0.1, 3.3)
    clean_ax(ax1)
    add_panel(ax1, "(a)")
    ax1.set_title("可导极大值点 $\Rightarrow$ 切线水平", fontweight="bold", pad=10)

    # ── Panel (b): y = x^3 counterexample ──
    x2 = np.linspace(-2.2, 2.2, 500)
    f2 = x2**3
    ax2.plot(x2, f2, color=CURVE, lw=2.2, zorder=3, label=r"$y=x^3$")

    # Mark origin: horizontal tangent but NOT extremum
    ax2.plot(0, 0, "o", color=DOT, ms=11, mec="white", mew=1.5, zorder=10)
    ax2.annotate(r"$f'(0)=0$", xy=(0, 0), xytext=(0.65, -1.05),
                 fontsize=10.5, fontweight="bold", color=DOT,
                 arrowprops=dict(arrowstyle="->", color=DOT, lw=1.2,
                                 connectionstyle="arc3,rad=-0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=DOT, alpha=0.9))

    # Horizontal tangent at origin
    tan2_x = np.linspace(-0.8, 0.8, 2)
    ax2.plot(tan2_x, [0, 0], color=TAN, lw=2.8, ls="-", zorder=4, alpha=0.85)
    ax2.annotate("切线水平", xy=(0.15, 0.12), fontsize=10, fontweight="bold",
                 color=TAN, bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=TAN, alpha=0.88))

    # Zone annotations: 左负右正 → not extremum
    ax2.fill_between(x2[x2 < -0.02], x2[x2 < -0.02]**3, 0,
                     alpha=0.08, color=NEG, zorder=0)
    ax2.fill_between(x2[x2 > 0.02], 0, x2[x2 > 0.02]**3,
                     alpha=0.08, color=POS, zorder=0)

    ax2.text(-1.5, -1.8, r"$f(x)<f(0)$", fontsize=10, color=NEG, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=NEG, alpha=0.7))
    ax2.text(1.2, 1.3, r"$f(x)>f(0)$", fontsize=10, color=POS, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=POS, alpha=0.7))

    # BLOCK label
    ax2.annotate(r"$\times$ 非极值！", xy=(0, 0), xytext=(1.2, -2.3),
                 fontsize=12, fontweight="heavy", color=DOT,
                 arrowprops=dict(arrowstyle="->", color=DOT, lw=1.5,
                                 connectionstyle="arc3,rad=-0.4"),
                 bbox=dict(boxstyle="round,pad=0.35", fc="#fff5f5", ec=DOT, alpha=0.92, lw=1.8))

    ax2.set_xlim(-2.5, 2.5)
    ax2.set_ylim(-3.0, 3.0)
    clean_ax(ax2)
    add_panel(ax2, "(b)")
    ax2.set_title(r"$y=x^3$：$f'(0)=0$ 但非极值（拐点）", fontweight="bold", pad=10)

    # ── Global title ──
    fig.suptitle("费马引理几何直观", fontsize=15, fontweight="bold", y=1.02)

    fig.tight_layout()
    out = SAVE + "fermat-geometric-intuition.png"
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    print(f"Saved {out}")


if __name__ == "__main__":
    fig_fermat_max()
    print("Done.")
