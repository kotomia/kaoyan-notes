"""Figures for §3.3 分布函数法 例：Z=XY（正方形均匀）与 Z=|X-Y|（正方形均匀）.

fig33-distfn-xy.png      : 方形 (0,a)^2 与双曲线 xy=z, 阴影 {xy<=z}.
fig33-distfn-absdiff.png : 方形 (1,3)^2 与带 |x-y|<=z, 补集为两角三角形.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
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


# ── (1) Z = XY on (0,a)^2 ──
fig, ax = plt.subplots(figsize=(6.2, 6.0))
a, z = 1.0, 0.3
xs = np.linspace(z, a, 200)
ys = z / xs
poly = [(0, 0), (a, 0)] + list(zip(xs[::-1], ys[::-1])) + [(0, a)]
ax.add_patch(Polygon(poly, closed=True, facecolor=FILL, alpha=0.6,
                     edgecolor="none", zorder=1))
ax.add_patch(Polygon([(0, 0), (a, 0), (a, a), (0, a)], closed=True,
                     facecolor="none", edgecolor="#111111", lw=1.8, zorder=3))
ax.plot(xs, ys, color=CURVE, lw=2.0, zorder=4)
ax.annotate(r"$xy=z$", (z / 0.55, 0.55), xytext=(0.40, 0.58),
            color=CURVE, fontsize=12.5)
ax.text(0.20, 0.72, r"$\{xy\leq z\}$", ha="center", va="center",
        color="#1B4F87", fontsize=12.5, fontweight="bold")
ax.plot([z], [a], "o", color=ACCENT, ms=5, zorder=5)
ax.plot([a], [z], "o", color=ACCENT, ms=5, zorder=5)
ax.annotate(r"$z/a$", (z, 0), xytext=(z, -0.10), color=ACCENT, fontsize=10.5, ha="center")
ax.annotate(r"$z/a$", (0, z), xytext=(-0.02, z), color=ACCENT, fontsize=10.5, ha="right")
bare(ax, (-0.10, 1.18), (-0.12, 1.18), [0, a], [0, a], r"$a$", r"$a$")
ax.set_xticklabels(["0", r"$a$"]); ax.set_yticklabels(["0", r"$a$"])
ax.set_title(r"$D=\{0<x<a,\ 0<y<a\}$ 与 $\{xy\leq z\}$", fontweight="bold", pad=8)
fig.tight_layout(); fig.savefig(SAVE + "fig33-distfn-xy.png"); plt.close(fig)
print("saved fig33-distfn-xy.png")

# ── (2) Z = |X-Y| on (1,3)^2 ──
fig, ax = plt.subplots(figsize=(6.4, 5.8))
lo, hi, z = 1.0, 3.0, 1.0
strip = [(lo, lo), (lo + z, lo), (hi, hi - z), (hi, hi), (hi - z, hi), (lo, lo + z)]
ax.add_patch(Polygon(strip, closed=True, facecolor=FILL, alpha=0.6,
                     edgecolor="none", zorder=1))
ax.add_patch(Polygon([(lo, lo), (hi, lo), (hi, hi), (lo, hi)], closed=True,
                     facecolor="none", edgecolor="#111111", lw=1.8, zorder=3))
for tri in [[(lo, lo + z), (lo, hi), (lo + z, hi)],
            [(lo + z, lo), (hi, lo), (hi, hi - z)]]:
    ax.add_patch(Polygon(tri, closed=True, facecolor="white", alpha=0.95,
                         edgecolor=ACCENT, lw=1.5, ls="--", zorder=2))
ax.plot([lo, lo + z], [lo + z, hi], color=CURVE, lw=2.0, zorder=4)
ax.plot([lo + z, hi], [lo, hi - z], color=CURVE, lw=2.0, zorder=4)
ax.annotate(r"$y=x+z$", (lo + z, hi), xytext=(1.38, 2.70),
            color=CURVE, fontsize=12)
ax.annotate(r"$y=x-z$", (hi, hi - z), xytext=(2.64, 1.20),
            color=CURVE, fontsize=12)
ax.text(1.75, 1.75, r"$\{|x-y|\leq z\}$", ha="center", va="center",
        color="#1B4F87", fontsize=12.5, fontweight="bold")
ax.text(1.28, 2.62, r"挖去", ha="center", va="center", color=ACCENT, fontsize=10.5)
ax.text(2.72, 1.30, r"挖去", ha="center", va="center", color=ACCENT, fontsize=10.5)
bare(ax, (0.7, 3.35), (0.7, 3.35), [1, 3], [1, 3], r"$x$", r"$y$")
ax.set_xticklabels([r"$1$", r"$3$"]); ax.set_yticklabels([r"$1$", r"$3$"])
ax.set_title(r"$D=\{1<x<3,\ 1<y<3\}$ 与 $\{|x-y|\leq z\}$", fontweight="bold", pad=8)
fig.tight_layout(); fig.savefig(SAVE + "fig33-distfn-absdiff.png"); plt.close(fig)
print("saved fig33-distfn-absdiff.png")
