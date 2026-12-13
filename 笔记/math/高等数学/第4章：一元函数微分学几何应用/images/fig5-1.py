"""Figure 5-1: Two sources of extremum — stationary point vs. corner point."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# ── rcParams (from research-figures skill) ────────────────────────
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "font.size": 11,
    "axes.titlesize": 13,
    "axes.labelsize": 11,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 150,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
})

# ── Colors ────────────────────────────────────────────────────────
BLUE   = "#2166AC"
RED    = "#B2182B"
GRAY   = "#555555"
LGRAY  = "#AAAAAA"
GREEN  = "#4DAF4A"
ORANGE = "#FF7F00"
SAVE   = "笔记/math/高等数学/第四章：一元函数微分学几何应用/images/"


def style_ax(ax, title):
    ax.set_title(title, fontweight="bold", pad=10)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.5)
    ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.5)
    ax.grid(True, ls=":", alpha=0.35)


def mark_extremum(ax, x, y, label, color=RED, offset=(20, 20)):
    ax.plot(x, y, "o", color=color, ms=10, mec="white", mew=1.3, zorder=10)
    ax.annotate(label, xy=(x, y), xytext=offset, textcoords="offset points",
                fontsize=11, fontweight="bold", color=color,
                arrowprops=dict(arrowstyle="->", color=color, lw=1.1,
                                connectionstyle="arc3,rad=0.2"),
                bbox=dict(boxstyle="round,pad=0.3", fc="white",
                          ec=color, alpha=0.85))


# ═══════════════════════════════════════════════════════════════════
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 4.2))

# ── Panel (a): y = x² — stationary point, horizontal tangent ──────
x_a = np.linspace(-1.6, 1.6, 300)
y_a = x_a**2

ax1.plot(x_a, y_a, color=BLUE, lw=2.2, zorder=2)

# Horizontal tangent line at x=0
x_tan = np.linspace(-0.7, 0.7, 50)
ax1.plot(x_tan, np.zeros_like(x_tan), color=RED, lw=2.0, ls="--",
         zorder=7, label=r"$f'(0)=0$ (切线水平)")

# Mark the stationary-minimum point
mark_extremum(ax1, 0, 0, "极小值点 (驻点)", color=RED, offset=(-72, -30))

# Tangent annotation text
ax1.annotate(r"斜率 $=0$", xy=(0.35, 0.02), fontsize=9, color=RED,
             fontstyle="italic")

ax1.set_xlim(-1.7, 1.7)
ax1.set_ylim(-0.25, 2.8)
style_ax(ax1, r"(a) $y=x^2$: 驻点 $\to$ 极小值")
ax1.legend(loc="upper center", framealpha=0.9, fontsize=9)

# ── Panel (b): y = |x| — corner point, no derivative ──────────────
x_b = np.linspace(-1.5, 1.5, 300)
y_b = np.abs(x_b)

ax2.plot(x_b, y_b, color=BLUE, lw=2.2, zorder=2)

# Left tangent (slope = -1)
x_tL = np.linspace(-0.7, -0.02, 60)
ax2.plot(x_tL, -x_tL, color=ORANGE, lw=1.8, ls="--", zorder=7)

# Right tangent (slope = +1)
x_tR = np.linspace(0.02, 0.7, 60)
ax2.plot(x_tR, x_tR, color=GREEN, lw=1.8, ls="--", zorder=7)

# Tangent arrow labels
ax2.annotate(r"$f'_-(0)=-1$", xy=(-0.45, 0.45), fontsize=9.5, color=ORANGE,
             fontweight="bold")
ax2.annotate(r"$f'_+(0)=+1$", xy=(0.18, 0.22), fontsize=9.5, color=GREEN,
             fontweight="bold")

# Mark the corner-minimum point
mark_extremum(ax2, 0, 0, "极小值点 (不可导)", color=RED, offset=(-78, -30))

# Corner indicator arc
ax2.annotate("", xy=(-0.12, 0.18), xytext=(0.12, 0.18),
             arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.0,
                             connectionstyle="angle,angleA=150,angleB=30,rad=8"))
ax2.text(0, 0.28, "角点", fontsize=9, color=GRAY, ha="center",
         bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=LGRAY, alpha=0.8))

# Derivative note
ax2.annotate(r"$f'(0)$ 不存在", xy=(0.55, 1.3), fontsize=9.5, color=RED,
             fontstyle="italic",
             bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=RED, alpha=0.75))

ax2.set_xlim(-1.65, 1.65)
ax2.set_ylim(-0.18, 2.5)
style_ax(ax2, r"(b) $y=|x|$: 不可导点 $\to$ 极小值")

fig.tight_layout()
fig.savefig(SAVE + "fig5-1-stationary-vs-corner.png")
plt.close(fig)
print("Saved fig5-1")
