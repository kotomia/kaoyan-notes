"""Figure for §3.3 分布函数法 例：Z=X+Y, f=2-x-y on (0,1)^2.

fig33-distfn-zcases.png : (a) 0<z<=1, D_z 为直角三角形;
                          (b) 1<z<2,  D_z 为正方形挖去右上角三角形.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import os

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


def square(ax):
    ax.add_patch(Rectangle((0, 0), 1, 1, facecolor="none",
                           edgecolor="#111111", lw=1.6, zorder=4))


def axes(ax):
    ax.annotate("", xy=(1.36, 0), xytext=(-0.15, 0),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.1))
    ax.annotate("", xy=(0, 1.36), xytext=(0, -0.15),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.1))
    ax.text(1.38, 0, r"$x$", color=GRAY, ha="left", va="center")
    ax.text(0, 1.38, r"$y$", color=GRAY, ha="center", va="bottom")
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.set_xlim(-0.18, 1.46); ax.set_ylim(-0.18, 1.46)
    ax.set_aspect("equal")
    ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
    ax.set_xticklabels(["0", "1"]); ax.set_yticklabels(["0", "1"])
    ax.tick_params(length=0, labelsize=10, colors=GRAY)


fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 5.0))

# ── (a) 0 < z <= 1 ──
z = 0.6
a.add_patch(Polygon([(0, 0), (z, 0), (0, z)], closed=True,
                    facecolor=FILL, alpha=0.6, edgecolor="none", zorder=1))
a.plot([0, z], [z, 0], color=CURVE, lw=1.9, zorder=3)
square(a)
a.annotate(r"$x+y=z$", (z * 0.5, z * 0.5),
           xytext=(z * 0.5 + 0.10, z * 0.5 + 0.18), color=CURVE, fontsize=12)
a.text(z / 2.3, z / 2.3 - 0.03, r"$D_z$", ha="center", va="center",
       color="#1B4F87", fontsize=13, fontweight="bold")
a.plot([z], [0], "o", color=ACCENT, ms=5, zorder=5)
a.plot([0], [z], "o", color=ACCENT, ms=5, zorder=5)
a.annotate(r"$z$", (z, 0), xytext=(z + 0.005, -0.14), color=ACCENT, fontsize=11)
a.annotate(r"$z$", (0, z), xytext=(-0.14, z), color=ACCENT, fontsize=11)
axes(a)
a.set_title(r"(a) $0<z\leq1$：$D_z$ 为直角三角形", fontweight="bold", pad=10)

# ── (b) 1 < z < 2 ──
z = 1.5
corner = [(1, 1), (1, z - 1), (z - 1, 1)]
b.add_patch(Rectangle((0, 0), 1, 1, facecolor=FILL, alpha=0.6,
                      edgecolor="none", zorder=1))
b.add_patch(Polygon(corner, closed=True, facecolor="white", alpha=0.96,
                    edgecolor=ACCENT, lw=1.6, ls="--", zorder=2))
b.plot([z - 1, 1], [1, z - 1], color=CURVE, lw=1.9, zorder=3)
square(b)
b.annotate(r"$x+y=z$", (1.0, 0.52), xytext=(1.02, 0.34),
           color=CURVE, fontsize=12)
b.text(0.40, 0.40, r"$D_z$", ha="center", va="center",
       color="#1B4F87", fontsize=13, fontweight="bold")
b.text(0.80, 0.86, r"挖去", ha="center", va="center", color=ACCENT, fontsize=11)
axes(b)
b.set_title(r"(b) $1<z<2$：$D_z$ 为正方形挖去右上角", fontweight="bold", pad=10)

fig.tight_layout()
fig.savefig(SAVE + "fig33-distfn-zcases.png")
plt.close(fig)
print("saved fig33-distfn-zcases.png")
