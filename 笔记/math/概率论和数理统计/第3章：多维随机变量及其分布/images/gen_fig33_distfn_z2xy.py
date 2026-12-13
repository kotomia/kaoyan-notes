"""Figure for §3.3 分布函数法 例：Z=2X-Y, f=1 on {0<x<1, 0<y<2x}.

fig33-distfn-z2xy.png : 三角形 D 被直线 y=2x-z 切出的 D_z（位于直线上方）.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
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

fig, ax = plt.subplots(figsize=(6.4, 6.0))

# 非零区域 D
ax.add_patch(Polygon([(0, 0), (1, 0), (1, 2)], closed=True,
                     facecolor="#F2F2F2", edgecolor="#111111", lw=1.8, zorder=1))
# 直线 y=2x-z (z=1)
ax.plot([0.5, 1], [0, 1], color=CURVE, lw=2.0, zorder=3)
# D_z = {y>=2x-z}
ax.add_patch(Polygon([(0, 0), (0.5, 0), (1, 1), (1, 2)], closed=True,
                     facecolor=FILL, alpha=0.62, edgecolor="none", zorder=2))
ax.plot([0.5, 1], [0, 1], color=CURVE, lw=2.0, zorder=4)
ax.add_patch(Polygon([(0, 0), (1, 0), (1, 2)], closed=True,
                     facecolor="none", edgecolor="#111111", lw=1.8, zorder=5))

# 标注
ax.annotate(r"$y=2x$", (0.75, 1.5), xytext=(0.72, 1.75),
            color="#111111", fontsize=12.5)
ax.annotate(r"$y=2x-z$", (0.75, 0.5), xytext=(0.66, 0.18),
            color=CURVE, fontsize=12.5)
ax.text(0.42, 0.85, r"$D_z$", ha="center", va="center",
        color="#1B4F87", fontsize=14, fontweight="bold")
ax.text(0.72, 0.30, r"$2x-y\leq z$ 之外", ha="center", va="center",
        color=ACCENT, fontsize=11)
ax.plot([0.5], [0], "o", color=ACCENT, ms=6, zorder=6)
ax.annotate(r"$z/2$", (0.5, 0), xytext=(0.50, -0.16),
            color=ACCENT, fontsize=11, ha="center")

# 坐标轴
ax.annotate("", xy=(1.40, 0), xytext=(-0.18, 0),
            arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.1))
ax.annotate("", xy=(0, 2.35), xytext=(0, -0.30),
            arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.1))
ax.text(1.42, 0, r"$x$", color=GRAY, ha="left", va="center")
ax.text(0, 2.37, r"$y$", color=GRAY, ha="center", va="bottom")
for sp in ["top", "right"]:
    ax.spines[sp].set_visible(False)
ax.set_xlim(-0.20, 1.45); ax.set_ylim(-0.32, 2.42)
ax.set_xticks([0, 1]); ax.set_yticks([0, 1, 2])
ax.tick_params(length=0, labelsize=10, colors=GRAY)
ax.set_title(r"$D=\{0<x<1,\ 0<y<2x\}$ 与 $D_z=\{y\geq 2x-z\}$",
             fontweight="bold", pad=8)

fig.tight_layout()
fig.savefig(SAVE + "fig33-distfn-z2xy.png")
plt.close(fig)
print("saved fig33-distfn-z2xy.png")
