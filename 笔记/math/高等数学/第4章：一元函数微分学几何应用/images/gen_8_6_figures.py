"""Generate figures for 8.6 参数方程作图."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# ── Font setup: CJK for labels, STIX for math ─────────────────────
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "font.size": 12,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "legend.fontsize": 9.5,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "figure.dpi": 150,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
})

SAVE = "<VAULT>/笔记/math/高等数学/第四章：一元函数微分学几何应用/images/"

# ── Colors ────────────────────────────────────────────────────────
BLUE   = "#2166AC"
RED    = "#B2182B"
GRAY   = "#555555"
LGRAY  = "#AAAAAA"
GREEN  = "#228833"
ORANGE = "#FF7F00"


def style_ax(ax, title, xlabel=r"$x$", ylabel=r"$y$"):
    ax.set_title(title, fontweight="bold", pad=12)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.6)
    ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.6)
    ax.grid(True, ls=":", alpha=0.35)


def mark_point(ax, x, y, label, color=RED, offset=(18, 18)):
    ax.plot(x, y, "o", color=color, ms=11, mec="white", mew=1.3, zorder=10)
    ax.annotate(
        label, xy=(x, y), xytext=offset, textcoords="offset points",
        fontsize=11, fontweight="bold", color=color,
        arrowprops=dict(arrowstyle="->", color=color, lw=1.2,
                        connectionstyle="arc3,rad=0.25"),
        bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=color, alpha=0.88))


# ═══════════════ Fig 1: x=t^3-3t, y=t^2 ═══════════════
def fig_parametric_loop():
    fig, ax = plt.subplots(figsize=(7.2, 5.0))

    # All branches with dense sampling
    # t in [-3.5, -1]: far right-to-left approaching top
    t1 = np.linspace(-3.5, -1, 250)
    x1, y1 = t1**3 - 3*t1, t1**2
    ax.plot(x1, y1, color=BLUE, lw=2.2, zorder=5)

    # t in [-1, 0]: from (2,1) down to origin
    t2 = np.linspace(-1, 0, 200)
    x2, y2 = t2**3 - 3*t2, t2**2
    ax.plot(x2, y2, color=BLUE, lw=2.2, zorder=5)

    # t in [0, 1]: from origin to (-2,1)
    t3 = np.linspace(0, 1, 200)
    x3, y3 = t3**3 - 3*t3, t3**2
    ax.plot(x3, y3, color=BLUE, lw=2.2, zorder=5)

    # t in [1, 3.5]: from (-2,1) up and right
    t4 = np.linspace(1, 3.5, 250)
    x4, y4 = t4**3 - 3*t4, t4**2
    ax.plot(x4, y4, color=BLUE, lw=2.2, zorder=5)

    # Key points
    mark_point(ax, 2, 1, r"$t=-1$: $(2,1)$ 竖直切线", color=RED, offset=(65, 28))
    mark_point(ax, 0, 0, r"$t=0$: $(0,0)$ 水平切线 (极大)", color=RED, offset=(-120, -38))
    mark_point(ax, -2, 1, r"$t=1$: $(-2,1)$ 竖直切线", color=RED, offset=(-60, 28))

    # Tangent line indicators
    # Vertical tangents at (2,1) and (-2,1)
    ax.plot([2, 2], [0.35, 1.65], color=ORANGE, lw=1.2, ls="--", alpha=0.65, zorder=4)
    ax.plot([-2, -2], [0.35, 1.65], color=ORANGE, lw=1.2, ls="--", alpha=0.65, zorder=4)
    # Horizontal tangent at (0,0)
    ax.plot([-0.65, 0.65], [0, 0], color=GREEN, lw=1.2, ls="--", alpha=0.65, zorder=4)

    # Direction arrows along curve (offset from key points for readability)
    # Arrow on far right branch (t ~ -2.5, going toward (2,1))
    i = 180
    ax.annotate("", xy=(x1[i+5], y1[i+5]), xytext=(x1[i], y1[i]),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.8, alpha=0.55))
    # Arrow between (-2,1) and origin, going downward (t ~ 0.5 in branch 3)
    i3 = 120
    ax.annotate("", xy=(x3[i3+8], y3[i3+8]), xytext=(x3[i3], y3[i3]),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.8, alpha=0.55))
    # Arrow on top-right branch (t ~ 1.8)
    i4 = 100
    ax.annotate("", xy=(x4[i4+10], y4[i4+10]), xytext=(x4[i4], y4[i4]),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.8, alpha=0.55))

    style_ax(ax, r"参数曲线 $x=t^3-3t,\;y=t^2\;(t\in\mathbb{R})$")

    ax.set_xlim(-4.5, 22)
    ax.set_ylim(-0.4, 12.5)
    ax.set_aspect(1.15)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-12-parametric-loop.png")
    plt.close(fig)
    print("Saved fig5-12-parametric-loop.png")


# ═══════════════ Fig 2: x=sin t, y=cos^2 t ═══════════════
def fig_parametric_parabola():
    fig, ax = plt.subplots(figsize=(6.5, 4.8))

    # Parabola arc y = 1 - x^2 on [-1, 1]
    x_arc = np.linspace(-1, 1, 300)
    y_arc = 1 - x_arc**2
    ax.plot(x_arc, y_arc, color=BLUE, lw=2.5, zorder=5, label=r"$y=1-x^2$")

    # Key points
    mark_point(ax, 0, 1, r"$t=\pi/2,3\pi/2$: 顶点 $(0,1)$", color=RED, offset=(-78, 18))
    mark_point(ax, -1, 0, r"$t=\pi$: $(-1,0)$", color=RED, offset=(-65, -32))
    mark_point(ax, 1, 0, r"$t=0$: $(1,0)$", color=RED, offset=(35, -32))

    # Direction arrows — curve traced twice as t runs [0, 2π)
    # t: 0→π/2: (1,0)→(0,1), i.e. top-left along arc
    # t: π/2→π: (0,1)→(-1,0), i.e. down-left along arc
    # t: π→3π/2: (-1,0)→(0,1), i.e. top-right along arc
    # t: 3π/2→2π: (0,1)→(1,0), i.e. down-right along arc
    # So each arc segment is traced once in each direction

    # Right half: at x≈0.55, one arrow down (t=0→π/2) and one arrow up (t=3π/2→2π)
    iR = 210  # x ≈ 0.55
    ax.annotate("", xy=(x_arc[iR+12], y_arc[iR+12]), xytext=(x_arc[iR], y_arc[iR]),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=2.0, alpha=0.55))
    ax.annotate("", xy=(x_arc[iR-12], y_arc[iR-12]), xytext=(x_arc[iR], y_arc[iR]),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=2.0, alpha=0.55))

    # Left half: at x≈-0.55
    iL = 90  # x ≈ -0.55
    ax.annotate("", xy=(x_arc[iL-12], y_arc[iL-12]), xytext=(x_arc[iL], y_arc[iL]),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=2.0, alpha=0.55))
    ax.annotate("", xy=(x_arc[iL+12], y_arc[iL+12]), xytext=(x_arc[iL], y_arc[iL]),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=2.0, alpha=0.55))

    # Annotation about double-trace
    ax.annotate(r"$t\in[0,2\pi)$ 内曲线被往返描过两次",
                xy=(0.05, 0.10), xycoords="axes fraction",
                fontsize=10, color=GRAY,
                bbox=dict(boxstyle="round,pad=0.4", fc="white", ec=LGRAY, alpha=0.9))

    style_ax(ax, r"参数曲线 $x=\sin t,\;y=\cos^2 t\;(0\leq t<2\pi)$")

    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-0.15, 1.28)
    ax.set_aspect('equal')

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-13-parametric-parabola.png")
    plt.close(fig)
    print("Saved fig5-13-parametric-parabola.png")


if __name__ == "__main__":
    fig_parametric_loop()
    fig_parametric_parabola()
    print("Done.")
