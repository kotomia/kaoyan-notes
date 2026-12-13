"""Figure: 例 12 较短一段的长度  X = min{T, 2-T}, T ~ U(0,2)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

VAULT = r"<VAULT>"
SAVE = os.path.join(VAULT, "images") + os.sep
os.makedirs(SAVE, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "font.size": 12, "axes.titlesize": 13, "axes.labelsize": 12,
    "legend.fontsize": 10, "xtick.labelsize": 10, "ytick.labelsize": 10,
    "figure.dpi": 150, "savefig.dpi": 200,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
    "mathtext.fontset": "stix", "axes.unicode_minus": False,
})
CURVE = "#2166AC"
ACCENT = "#B2182B"
FILL = "#9ECAE1"
GRAY = "#555555"


def style(ax, title, xl=r"$t$", yl=r"$X$"):
    ax.set_title(title, fontweight="bold", pad=10)
    ax.set_xlabel(xl); ax.set_ylabel(yl)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.grid(True, ls=":", alpha=0.35)


t = np.linspace(0, 2, 400)
g = np.minimum(t, 2 - t)          # 三角形, 峰值 1 在 t=1
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

# (a) 0 <= x0 < 1 : 两端各一段
x0 = 0.6
ax1.plot(t, g, color=CURVE, lw=2.3, label=r"$X=\min\{T,2-T\}$")
ax1.axhline(x0, color=ACCENT, lw=1.8, ls="--", label=r"$X=x_0$")
ax1.axvspan(0, x0, color=FILL, alpha=0.4, zorder=0)
ax1.axvspan(2 - x0, 2, color=FILL, alpha=0.4, zorder=0)
ax1.annotate(r"$[0,x_0]$", (x0 / 2, 0.1), ha="center", color="#1B4F87")
ax1.annotate(r"$[2-x_0,2]$", (2 - x0 / 2, 0.1), ha="center", color="#1B4F87")
style(ax1, r"(a) $0\leq x_0<1$：两端各长 $x_0$，共 $2x_0$")
ax1.set_ylim(-0.05, 1.2); ax1.set_xlim(0, 2); ax1.legend(loc="upper center")

# (b) x0 >= 1 : 整条曲线在直线下方
x0 = 1.25
ax2.plot(t, g, color=CURVE, lw=2.3, label=r"$X=\min\{T,2-T\}$")
ax2.axhline(x0, color=ACCENT, lw=1.8, ls="--", label=r"$X=x_0$")
ax2.axvspan(0, 2, color=FILL, alpha=0.4, zorder=0)
style(ax2, r"(b) $x_0\geq1$：整条曲线在直线下方，$F_X=1$")
ax2.set_ylim(-0.05, 1.45); ax2.set_xlim(0, 2); ax2.legend(loc="upper center")

fig.tight_layout()
fig.savefig(SAVE + "fig26-8-cdf-shorter.png")
plt.close(fig)
print("saved fig26-8-cdf-shorter.png")
