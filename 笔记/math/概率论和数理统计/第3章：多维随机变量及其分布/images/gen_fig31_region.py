"""Figures for §3.1 联合分布函数的几何含义.

fig31-1-cdf-region.png : (a) F(x,y)=P{X<=x, Y<=y} 的左下方无穷角形区域;
                         (b) 矩形概率 P{a<X<=b, c<Y<=d} 由四个角形区域容斥给出.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import os

VAULT = r"<VAULT>"
SAVE = os.path.join(VAULT, "images") + os.sep
os.makedirs(SAVE, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "font.size": 12, "axes.titlesize": 12.5, "axes.labelsize": 11.5,
    "legend.fontsize": 10, "xtick.labelsize": 10, "ytick.labelsize": 10,
    "figure.dpi": 150, "savefig.dpi": 200,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
    "mathtext.fontset": "stix", "axes.unicode_minus": False,
})
CURVE = "#2166AC"
ACCENT = "#B2182B"
FILL = "#9ECAE1"
GREEN = "#7FBF7B"
GRAY = "#555555"


def axis_lines(ax, xlim, ylim):
    ax.annotate("", xy=(xlim[1], 0), xytext=(xlim[0], 0),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.1))
    ax.annotate("", xy=(0, ylim[1]), xytext=(0, ylim[0]),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.1))
    ax.text(xlim[1], -0.18, r"$x$", color=GRAY, ha="right", va="top")
    ax.text(0.08, ylim[1], r"$y$", color=GRAY, ha="left", va="top")
    for sp in ["top", "right", "left", "bottom"]:
        ax.spines[sp].set_visible(False)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_xticks([])
    ax.set_yticks([])


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 5.0))

# ── (a) F(x,y) 的左下方无穷角形区域 ──
xlim, ylim = (-4.2, 3.2), (-3.2, 2.6)
x0, y0 = 1.7, 1.2
ax1.add_patch(Rectangle((xlim[0], ylim[0]), x0 - xlim[0], y0 - ylim[0],
                        facecolor=FILL, alpha=0.42, edgecolor="none", zorder=0))
# 无穷延伸的箭头
ax1.annotate("", xy=(xlim[0] + 0.15, y0 / 2), xytext=(x0 - 1.4, y0 / 2),
             arrowprops=dict(arrowstyle="-|>", color=CURVE, lw=1.6))
ax1.annotate("", xy=(x0 / 2, ylim[0] + 0.15), xytext=(x0 / 2, y0 - 0.9),
             arrowprops=dict(arrowstyle="-|>", color=CURVE, lw=1.6))
ax1.axvline(x0, color=ACCENT, lw=1.7, ls="--")
ax1.axhline(y0, color=ACCENT, lw=1.7, ls="--")
ax1.plot([x0], [y0], "o", color=ACCENT, ms=9, mec="white", mew=1.3, zorder=6)
ax1.annotate(r"$(x,\,y)$", (x0, y0), xytext=(x0 + 0.15, y0 + 0.18),
             color=ACCENT, fontweight="bold")
ax1.text(x0 / 2, y0 / 2 + 0.05, r"$\{X\leq x,\ Y\leq y\}$",
         ha="center", va="center", color="#1B4F87", fontsize=12.5)
axis_lines(ax1, xlim, ylim)
ax1.set_title(r"(a) $F(x,y)=P\{X\leq x,\ Y\leq y\}$：左下方无穷角形区域",
              fontweight="bold", pad=10)

# ── (b) 矩形区域由四个角形区域容斥给出 ──
xlim, ylim = (-4.2, 3.2), (-3.2, 2.6)
a, b, c, d = -0.3, 2.2, 0.2, 1.9
# 三个角形区域（差集/容斥）
ax2.add_patch(Rectangle((xlim[0], ylim[0]), b - xlim[0], d - ylim[0],
                        facecolor=FILL, alpha=0.42, edgecolor="none", zorder=0))
# 挖去左带 (x<=a) 与下带 (y<=c)
ax2.add_patch(Rectangle((xlim[0], ylim[0]), a - xlim[0], d - ylim[0],
                        facecolor="white", alpha=0.82, edgecolor="none", zorder=1))
ax2.add_patch(Rectangle((xlim[0], ylim[0]), b - xlim[0], c - ylim[0],
                        facecolor="white", alpha=0.82, edgecolor="none", zorder=1))
# 矩形高亮
ax2.add_patch(Rectangle((a, c), b - a, d - c, facecolor=GREEN, alpha=0.55,
                        edgecolor=CURVE, lw=1.6, zorder=3))
for xv, yv, lab in [(a, c, "$(a,c)$"), (b, c, "$(b,c)$"),
                    (a, d, "$(a,d)$"), (b, d, "$(b,d)$")]:
    ax2.plot([xv], [yv], "o", color=ACCENT, ms=6.5, mec="white", mew=1.1, zorder=6)
    ax2.annotate(lab, (xv, yv), xytext=(xv + 0.12, yv + 0.12),
                 color=ACCENT, fontsize=10.5)
ax2.text((a + b) / 2, (c + d) / 2, r"$P\{a<X\leq b,$" "\n" r"$c<Y\leq d\}$",
         ha="center", va="center", color="#1B4F87", fontsize=11)
axis_lines(ax2, xlim, ylim)
ax2.set_title(r"(b) 矩形概率 $=F(b,d)-F(a,d)-F(b,c)+F(a,c)$",
              fontweight="bold", pad=10)

fig.tight_layout()
fig.savefig(SAVE + "fig31-1-cdf-region.png")
plt.close(fig)
print("saved fig31-1-cdf-region.png")
