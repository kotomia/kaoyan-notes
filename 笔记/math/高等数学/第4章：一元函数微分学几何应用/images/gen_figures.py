"""Generate research-quality figures for Examples 1-4 of 单调性与极值."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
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
SAVE = "笔记/math/高等数学/第四章：一元函数微分学几何应用/images/"

# ── Colors ────────────────────────────────────────────────────────
BLUE   = "#2166AC"
RED    = "#B2182B"
GRAY   = "#555555"
LGRAY  = "#AAAAAA"
LBLUE  = "#92C5DE"
ORANGE = "#FF7F00"


def style_ax(ax, title, xlabel="$x$", ylabel="$f(x)$"):
    ax.set_title(title, fontweight="bold", pad=12)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.axhline(y=0, color=LGRAY, linewidth=0.6, linestyle="--", alpha=0.6)
    ax.axvline(x=0, color=LGRAY, linewidth=0.6, linestyle="--", alpha=0.6)
    ax.grid(True, linestyle=":", alpha=0.35)


def mark_point(ax, x, y, label, color=RED, offset=(18, 18)):
    ax.plot(x, y, "o", color=color, markersize=11, markeredgecolor="white",
            markeredgewidth=1.3, zorder=10)
    ax.annotate(
        label, xy=(x, y), xytext=offset, textcoords="offset points",
        fontsize=11.5, fontweight="bold", color=color,
        arrowprops=dict(arrowstyle="->", color=color, lw=1.2,
                        connectionstyle="arc3,rad=0.25"),
        bbox=dict(boxstyle="round,pad=0.35", facecolor="white",
                  edgecolor=color, alpha=0.88))


# ═══════════════════════════════════════════════════════════════════
#  Figure 1: Removable discontinuity → Maximum
# ═══════════════════════════════════════════════════════════════════
def fig_ex1():
    fig, ax = plt.subplots(figsize=(6.2, 4.4))

    xL = np.linspace(-1.5, -0.06, 220)
    xR = np.linspace(0.06, 1.5, 220)
    ax.plot(xL, np.abs(xL), color=BLUE, lw=2.2, label=r"$|x|\;(x\neq 0)$")
    ax.plot(xR, np.abs(xR), color=BLUE, lw=2.2)

    # Hole at limit point
    ax.plot(0, 0, "o", color=BLUE, ms=11, mfc="white", mec=BLUE, mew=2.2,
            zorder=9, label=r"$\lim_{x\to 0}|x|=0$ (hole)")

    # Maximum
    mark_point(ax, 0, 1, "极大值 (0,1)", color=RED, offset=(62, -8))

    # Shade the gap region
    ax.axvspan(-0.07, 0.07, alpha=0.12, color=RED)

    ax.set_xlim(-1.65, 1.65)
    ax.set_ylim(-0.18, 1.42)
    style_ax(ax, "例1: 可去间断点为极大值")
    ax.legend(loc="lower center", framealpha=0.92, ncol=1, fontsize=9.5)
    fig.tight_layout()
    fig.savefig(SAVE + "ex1-removable-max.png")
    plt.close(fig)
    print("Saved ex1")


# ═══════════════════════════════════════════════════════════════════
#  Figure 2: Jump discontinuity → Minimum
# ═══════════════════════════════════════════════════════════════════
def fig_ex2():
    fig, ax = plt.subplots(figsize=(6.2, 4.4))

    # Left branch: y = -x, x ≤ 0
    xL = np.linspace(-1.5, 0, 220)
    ax.plot(xL, -xL, color=BLUE, lw=2.2, label=r"$f(x)=-x\;(x\leq 0)$")

    # Right branch: y = 1, x > 0
    xR = np.linspace(0.025, 1.5, 220)
    ax.plot(xR, np.ones_like(xR), color=BLUE, lw=2.2,
            label=r"$f(x)=1\;(x>0)$")

    # Hollow at (0,1) for right limit
    ax.plot(0, 1, "o", color=BLUE, ms=11, mfc="white", mec=BLUE, mew=2.2,
            zorder=9, label=r"$\lim_{x\to 0^+}f(x)=1$")

    # Solid at (0,0) — actual value = minimum
    ax.plot(0, 0, "o", color=BLUE, ms=11, zorder=9, label=r"$f(0)=0$")

    # Minimum mark
    mark_point(ax, 0, 0, "极小值 (0,0)", color=RED, offset=(-75, -28))

    # Jump indicator
    ax.annotate("", xy=(0.07, 0.88), xytext=(0.07, 0.12),
                arrowprops=dict(arrowstyle="<->", color=GRAY, lw=1.6))
    ax.text(0.15, 0.48, "跳跃", fontsize=10, color=GRAY, va="center")

    ax.set_xlim(-1.65, 1.65)
    ax.set_ylim(-0.30, 1.50)
    style_ax(ax, "例2: 跳跃间断点为极小值")
    ax.legend(loc="upper left", framealpha=0.92, fontsize=9)
    fig.tight_layout()
    fig.savefig(SAVE + "ex2-jump-min.png")
    plt.close(fig)
    print("Saved ex2")


# ═══════════════════════════════════════════════════════════════════
#  Figure 3: Infinite discontinuity → Minimum
# ═══════════════════════════════════════════════════════════════════
def fig_ex3():
    fig, ax = plt.subplots(figsize=(6.2, 4.4))

    xL = np.linspace(-2.8, -0.14, 500)
    xR = np.linspace(0.14, 2.8, 500)
    ax.plot(xL, 1/xL**2, color=BLUE, lw=2.0, label=r"$1/x^2\;(x\neq 0)$")
    ax.plot(xR, 1/xR**2, color=BLUE, lw=2.0)

    # Asymptote
    ax.axvline(x=0, color=GRAY, lw=1.2, ls=(0, (5, 4)), alpha=0.7,
               label=r"渐近线 $x=0$")

    # Minimum
    mark_point(ax, 0, -1, "极小值 (0,−1)", color=RED, offset=(55, 35))

    # Annotation
    ax.annotate(r"$\lim_{x\to 0}\frac{1}{x^2}=+\infty$",
                xy=(0.5, 16), fontsize=10, color=GRAY, fontstyle="italic")

    ax.set_xlim(-2.9, 2.9)
    ax.set_ylim(-1.7, 14)
    style_ax(ax, "例3: 无穷间断点为极小值")
    ax.legend(loc="upper center", framealpha=0.92, fontsize=9)
    fig.tight_layout()
    fig.savefig(SAVE + "ex3-infinite-min.png")
    plt.close(fig)
    print("Saved ex3")


# ═══════════════════════════════════════════════════════════════════
#  Figure 4: Oscillating discontinuity → Maximum
# ═══════════════════════════════════════════════════════════════════
def fig_ex4():
    fig, ax = plt.subplots(figsize=(6.2, 4.8))

    # Adaptive sampling: dense near 0 for oscillations
    x_near = np.logspace(-4.5, np.log10(0.3), 4000)
    x_near = np.concatenate([-x_near[::-1], x_near])
    x_farL = np.linspace(-0.9, -0.301, 250)
    x_farR = np.linspace(0.301, 0.9, 250)
    x_all = np.sort(np.concatenate([x_farL, x_near, x_farR]))
    x_all = x_all[np.abs(x_all) > 1e-12]

    y = np.sin(1 / x_all)
    ax.plot(x_all, y, color=BLUE, lw=0.65, alpha=0.88,
            label=r"$\sin(1/x)\;(x\neq 0)$")

    # Envelope lines
    ax.axhline(y=1, color=LBLUE, lw=0.7, ls=":", alpha=0.55)
    ax.axhline(y=-1, color=LBLUE, lw=0.7, ls=":", alpha=0.55)
    ax.fill_between([-0.9, 0.9], -1, 1, alpha=0.04, color=BLUE,
                     label=r"值域 $[-1,1]$")

    # Maximum
    mark_point(ax, 0, 2, "极大值 (0,2)", color=RED, offset=(38, -18))

    # Inset: zoom on oscillations near origin
    ax_in = ax.inset_axes([0.56, 0.52, 0.40, 0.40])
    x_zoom = np.logspace(-4.5, np.log10(0.07), 2500)
    x_zoom = np.concatenate([-x_zoom[::-1], x_zoom])
    x_zoom = x_zoom[np.abs(x_zoom) > 1e-12]
    ax_in.plot(x_zoom, np.sin(1/x_zoom), color=BLUE, lw=0.45, alpha=0.9)
    ax_in.set_xlim(-0.055, 0.055)
    ax_in.set_ylim(-1.15, 1.15)
    ax_in.set_title("近原点放大", fontsize=8, pad=3)
    ax_in.tick_params(labelsize=6)
    ax_in.grid(True, ls=":", alpha=0.3)
    for sp in ["top", "right"]:
        ax_in.spines[sp].set_visible(False)

    # Connect zoom region
    ax.axvspan(-0.09, 0.09, alpha=0.07, color=ORANGE)
    ax.annotate("", xy=(0.35, 1.45), xytext=(0.11, 1.45),
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.2))

    ax.set_xlim(-0.95, 0.95)
    ax.set_ylim(-1.35, 2.65)
    style_ax(ax, "例4: 振荡间断点为极大值")
    ax.legend(loc="lower left", framealpha=0.92, fontsize=8.5)
    fig.tight_layout()
    fig.savefig(SAVE + "ex4-oscillating-max.png")
    plt.close(fig)
    print("Saved ex4")


if __name__ == "__main__":
    fig_ex1()
    fig_ex2()
    fig_ex3()
    fig_ex4()
    print("Done — all 4 figures saved.")
