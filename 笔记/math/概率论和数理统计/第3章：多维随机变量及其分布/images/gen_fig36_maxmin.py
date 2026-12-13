"""Figures for §3.6 最大值与最小值的分布 例4/6/7/9/10.

fig36-ex4-minmax.png   : [0,4]^2, {max<=3}=[0,3]^2 与 {min>3}=(3,4]^2.
fig36-ex6-expmin.png   : Exp(2) 密度, 阴影 {2<min<=3}.
fig36-ex7-side.png     : (-1,2)^2, 事件 {min<=1<=max} 与补集.
fig36-ex9-max.png      : (0,1)^2, {max<=z}=[0,z]^2.
fig36-ex10-densities.png: N(0,2) 密度 与 半正态 |X-Y| 密度.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import numpy as np, os

VAULT = r"<VAULT>"
SAVE = os.path.join(VAULT, "images") + os.sep
os.makedirs(SAVE, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "font.size": 12, "axes.titlesize": 12.5, "axes.labelsize": 11.5,
    "figure.dpi": 150, "savefig.dpi": 200,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
    "mathtext.fontset": "stix", "axes.unicode_minus": False,
})
CURVE = "#2166AC"; ACCENT = "#B2182B"; FILL = "#9ECAE1"; GRAY = "#555555"


def bare(ax, xlim, ylim, xticks, yticks, xlab, ylab):
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.set_xticks(xticks); ax.set_yticks(yticks)
    ax.tick_params(length=0, labelsize=10.5, colors=GRAY)
    ax.set_xlabel(xlab, color=GRAY); ax.set_ylabel(ylab, color=GRAY)


# ── (1) 例4: [0,4]^2 ──
fig, ax = plt.subplots(figsize=(5.8, 5.6))
lo, hi, z = 0, 4, 3
ax.add_patch(Rectangle((lo, lo), z - lo, z - lo, facecolor=FILL, alpha=0.65,
                       edgecolor="none", zorder=1))
ax.add_patch(Rectangle((z, z), hi - z, hi - z, facecolor=ACCENT, alpha=0.35,
                       edgecolor="none", zorder=1))
ax.add_patch(Rectangle((lo, lo), hi - lo, hi - lo, facecolor="none",
                       edgecolor="#111111", lw=1.8, zorder=3))
ax.plot([z, z], [lo, hi], ls="--", color=CURVE, lw=1.3, zorder=2)
ax.plot([lo, hi], [z, z], ls="--", color=CURVE, lw=1.3, zorder=2)
ax.text(1.5, 1.5, r"$\{\max\leq 3\}$", ha="center", va="center",
        color="#1B4F87", fontsize=13, fontweight="bold")
ax.text(3.55, 3.55, r"$\{\min>3\}$", ha="center", va="center",
        color=ACCENT, fontsize=12, fontweight="bold")
bare(ax, (-0.25, 4.45), (-0.25, 4.45), [0, 3, 4], [0, 3, 4], r"$x$", r"$y$")
ax.set_xticklabels(["0", "3", "4"]); ax.set_yticklabels(["0", "3", "4"])
ax.set_title(r"$X,Y\sim U(0,4)$：$\{\max\leq3\}=[0,3]^2$，$\{\min>3\}=(3,4]^2$",
             fontweight="bold", pad=8)
fig.tight_layout(); fig.savefig(SAVE + "fig36-ex4-minmax.png"); plt.close(fig)
print("saved fig36-ex4-minmax.png")

# ── (2) 例6: Exp(2) 密度, 2<min<=3 ──
fig, ax = plt.subplots(figsize=(6.6, 4.3))
x = np.linspace(0, 5, 500)
y = 2 * np.exp(-2 * x)
ax.plot(x, y, color=CURVE, lw=2.0)
xs = np.linspace(2, 3, 200)
ax.fill_between(xs, 2 * np.exp(-2 * xs), color=FILL, alpha=0.8)
ax.plot([2, 2], [0, 2 * np.exp(-4)], ls="--", color=ACCENT, lw=1.3)
ax.plot([3, 3], [0, 2 * np.exp(-6)], ls="--", color=ACCENT, lw=1.3)
ax.annotate(r"$2$", (2, 0), xytext=(2, -0.10), color=ACCENT, ha="center", fontsize=11)
ax.annotate(r"$3$", (3, 0), xytext=(3, -0.10), color=ACCENT, ha="center", fontsize=11)
ax.text(2.5, 0.06, r"$P\{2<\min\leq3\}$", ha="center", va="bottom",
        color="#1B4F87", fontsize=12, fontweight="bold")
for sp in ["top", "right"]:
    ax.spines[sp].set_visible(False)
ax.set_xlim(0, 5); ax.set_ylim(0, 2.15)
ax.set_yticks([0, 1, 2]); ax.set_xticks([0, 2, 3, 4, 5])
ax.tick_params(length=0, labelsize=10.5, colors=GRAY)
ax.set_xlabel(r"$z$", color=GRAY); ax.set_ylabel(r"密度", color=GRAY)
ax.set_title(r"$\min\{X,Y\}\sim Exp(2)$，$P\{2<\min\leq3\}=e^{-4}-e^{-6}$",
             fontweight="bold", pad=8)
fig.tight_layout(); fig.savefig(SAVE + "fig36-ex6-expmin.png"); plt.close(fig)
print("saved fig36-ex6-expmin.png")

# ── (3) 例7: (-1,2)^2, {min<=1<=max} ──
fig, ax = plt.subplots(figsize=(5.9, 5.7))
lo, hi, z = -1, 2, 1
# 事件 E：左上 + 右下
ax.add_patch(Rectangle((lo, z), z - lo, hi - z, facecolor=FILL, alpha=0.7,
                       edgecolor="none", zorder=1))
ax.add_patch(Rectangle((z, lo), hi - z, z - lo, facecolor=FILL, alpha=0.7,
                       edgecolor="none", zorder=1))
# 补集：左下 + 右上
ax.add_patch(Rectangle((lo, lo), z - lo, z - lo, facecolor=ACCENT, alpha=0.18,
                       edgecolor="none", zorder=0))
ax.add_patch(Rectangle((z, z), hi - z, hi - z, facecolor=ACCENT, alpha=0.18,
                       edgecolor="none", zorder=0))
ax.add_patch(Rectangle((lo, lo), hi - lo, hi - lo, facecolor="none",
                       edgecolor="#111111", lw=1.8, zorder=3))
ax.plot([z, z], [lo, hi], ls="--", color=CURVE, lw=1.3, zorder=2)
ax.plot([lo, hi], [z, z], ls="--", color=CURVE, lw=1.3, zorder=2)
ax.text(0.0, 1.5, r"$E$", ha="center", va="center",
        color="#1B4F87", fontsize=14, fontweight="bold")
ax.text(1.5, 0.0, r"$E$", ha="center", va="center",
        color="#1B4F87", fontsize=14, fontweight="bold")
ax.text(-0.5, 0.0, "都$<1$", ha="center", va="center", color=ACCENT, fontsize=10)
ax.text(1.5, 1.5, "都$>1$", ha="center", va="center", color=ACCENT, fontsize=10)
bare(ax, (-1.3, 2.35), (-1.3, 2.35), [lo, z, hi], [lo, z, hi], r"$x$", r"$y$")
ax.set_xticklabels([r"$-1$", r"$1$", r"$2$"]); ax.set_yticklabels([r"$-1$", r"$1$", r"$2$"])
ax.set_title(r"$E=\{\min\leq1\leq\max\}$（蓝）；补集两者同侧（红）",
             fontweight="bold", pad=8)
fig.tight_layout(); fig.savefig(SAVE + "fig36-ex7-side.png"); plt.close(fig)
print("saved fig36-ex7-side.png")

# ── (4) 例9: (0,1)^2, {max<=z}=[0,z]^2 ──
fig, ax = plt.subplots(figsize=(5.6, 5.5))
lo, hi, z = 0, 1, 0.6
ax.add_patch(Rectangle((lo, lo), z, z, facecolor=FILL, alpha=0.75,
                       edgecolor="none", zorder=1))
ax.add_patch(Rectangle((lo, lo), 1, 1, facecolor="none",
                       edgecolor="#111111", lw=1.8, zorder=3))
ax.plot([z, z], [lo, hi], ls="--", color=CURVE, lw=1.4, zorder=2)
ax.plot([lo, hi], [z, z], ls="--", color=CURVE, lw=1.4, zorder=2)
ax.text(z / 2, z / 2, r"$\{\max\leq z\}$", ha="center", va="center",
        color="#1B4F87", fontsize=12.5, fontweight="bold")
bare(ax, (-0.06, 1.12), (-0.06, 1.12), [0, z, 1], [0, z, 1], r"$x$", r"$y$")
ax.set_xticklabels(["0", r"$z$", "1"]); ax.set_yticklabels(["0", r"$z$", "1"])
ax.set_title(r"$f(x,y)=x+y$（单位正方形）：$\{\max\leq z\}=[0,z]^2$",
             fontweight="bold", pad=8)
fig.tight_layout(); fig.savefig(SAVE + "fig36-ex9-max.png"); plt.close(fig)
print("saved fig36-ex9-max.png")

# ── (5) 例10: N(0,2) 与 半正态 密度 ──
fig, ax = plt.subplots(figsize=(6.8, 4.3))
x = np.linspace(-4, 4, 500)
f1 = 1 / (2 * np.sqrt(np.pi)) * np.exp(-x ** 2 / 4)
ax.plot(x, f1, color=CURVE, lw=2.0, label=r"$f_{Z_1}$：$N(0,2)$")
x2 = np.linspace(0, 4, 300)
f2 = 1 / np.sqrt(np.pi) * np.exp(-x2 ** 2 / 4)
ax.plot(x2, f2, color=ACCENT, lw=2.0, ls="--", label=r"$f_{Z_2}$：$|X-Y|$（半正态）")
for sp in ["top", "right"]:
    ax.spines[sp].set_visible(False)
ax.set_xlim(-4, 4); ax.set_ylim(0, 0.62)
ax.axhline(0, color="#111111", lw=1.0)
ax.legend(loc="upper right", frameon=False, fontsize=10.5)
ax.set_xticks([-4, -2, 0, 2, 4]); ax.set_yticks([])
ax.tick_params(length=0, labelsize=10.5, colors=GRAY)
ax.set_xlabel(r"$z$", color=GRAY)
ax.set_title(r"$f_{Z_1}=\frac{1}{2\sqrt{\pi}}e^{-z^2/4}$，$f_{Z_2}=\frac{1}{\sqrt{\pi}}e^{-z^2/4}\,(z\geq0)$",
             fontweight="bold", pad=8)
fig.tight_layout(); fig.savefig(SAVE + "fig36-ex10-densities.png"); plt.close(fig)
print("saved fig36-ex10-densities.png")
