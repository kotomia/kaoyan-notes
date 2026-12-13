"""Generate Figures for §2.6 数形结合求分布函数.

fig26-1-cdf-squares.png : 例 6  Y = X^2, X ~ N(0,1)
fig26-2-cdf-sine.png    : 例 7  Y = sin X, X 密度 2x/pi^2 on (0,pi)
"""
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


def style(ax, title, xl, yl):
    ax.set_title(title, fontweight="bold", pad=10)
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.axhline(y=0, color=GRAY, lw=0.6, ls="--", alpha=0.5)
    ax.grid(True, ls=":", alpha=0.35)


# ══════════════════════════════════════════════════════════════════
# 例 6: Y = X^2, X ~ N(0,1)   →  {X^2 <= y} = { |X| <= sqrt(y) }
# ══════════════════════════════════════════════════════════════════
def fig_squares():
    x = np.linspace(-2.6, 2.6, 500)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    # ── (a) y0 <= 0 : 无交点，F = 0 ──
    y0 = -0.35
    ax1.plot(x, x ** 2, color=CURVE, lw=2.2, label=r"$Y=X^2$")
    ax1.axhline(y0, color=ACCENT, lw=1.8, ls="--", label=r"$Y=y_0\ (y_0\leq0)$")
    style(ax1, r"(a) $y_0\leq0$：曲线全在直线上方，$\{X^2\leq y_0\}=\varnothing$",
          r"$x$", r"$Y$")
    ax1.set_ylim(-1.0, 4.5)
    ax1.legend(loc="upper center")

    # ── (b) y0 > 0 : 区间 [-sqrt(y0), sqrt(y0)] ──
    y0 = 1.5
    r = np.sqrt(y0)
    ax2.plot(x, x ** 2, color=CURVE, lw=2.2, label=r"$Y=X^2$")
    ax2.axhline(y0, color=ACCENT, lw=1.8, ls="--", label=r"$Y=y_0\ (y_0>0)$")
    ax2.fill_between([-r, r], 0, y0, color=FILL, alpha=0.35, zorder=0)
    ax2.plot([-r, r], [y0, y0], "o", color=ACCENT, ms=9, mec="white", mew=1.3, zorder=5)
    for xr, s in [(-r, r"$-\sqrt{y_0}$"), (r, r"$\sqrt{y_0}$")]:
        ax2.annotate(s, (xr, y0), xytext=(xr, y0 + 0.75), ha="center",
                     color=ACCENT, fontweight="bold")
    ax2.annotate(r"$|X|\leq\sqrt{y_0}$", (0, y0 / 2), ha="center", color="#1B4F87")
    style(ax2, r"(b) $y_0>0$：$x$ 范围 $[-\sqrt{y_0},\,\sqrt{y_0}]$", r"$x$", r"$Y$")
    ax2.set_ylim(-1.0, 4.5)
    ax2.legend(loc="upper center")

    fig.tight_layout()
    fig.savefig(SAVE + "fig26-1-cdf-squares.png")
    plt.close(fig)
    print("saved fig26-1-cdf-squares.png")


# ══════════════════════════════════════════════════════════════════
# 例 7: Y = sin X on (0,pi) → {sin X <= y0} 为两段 ∪ 一段
# ══════════════════════════════════════════════════════════════════
def fig_sine():
    x = np.linspace(0, np.pi, 500)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    # ── (a) 0 <= y0 <= 1 : 两段 ──
    y0 = 0.5
    a = np.arcsin(y0)          # 前段终点
    b = np.pi - a              # 后段起点
    ax1.plot(x, np.sin(x), color=CURVE, lw=2.2, label=r"$Y=\sin X$")
    ax1.axhline(y0, color=ACCENT, lw=1.8, ls="--", label=r"$Y=y_0\ (0\leq y_0\leq1)$")
    ax1.axvspan(0, a, color=FILL, alpha=0.35, zorder=0)
    ax1.axvspan(b, np.pi, color=FILL, alpha=0.35, zorder=0)
    for xb in (a, b):
        ax1.plot([xb], [y0], "o", color=ACCENT, ms=9, mec="white", mew=1.3, zorder=5)
    ax1.annotate(r"$\Delta_1$", (a / 2, y0 / 2), ha="center", color="#1B4F87")
    ax1.annotate(r"$\Delta_2$", ((b + np.pi) / 2, y0 / 2), ha="center", color="#1B4F87")
    style(ax1,
          r"(a) $0\leq y_0\leq1$：两段 $\Delta_1=[0,\arcsin y_0]$，"
          r"$\Delta_2=[\pi-\arcsin y_0,\pi]$",
          r"$x$", r"$Y$")
    ax1.set_ylim(-0.35, 1.55)
    ax1.legend(loc="upper right")

    # ── (b) y0 > 1 : 全部在下 → F = 1 ──
    y0 = 1.3
    ax2.plot(x, np.sin(x), color=CURVE, lw=2.2, label=r"$Y=\sin X$")
    ax2.axhline(y0, color=ACCENT, lw=1.8, ls="--", label=r"$Y=y_0\ (y_0>1)$")
    ax2.axvspan(0, np.pi, color=FILL, alpha=0.35, zorder=0)
    style(ax2, r"(b) $y_0>1$：曲线全在直线下方，$\{\sin X\leq y_0\}=(0,\pi)$",
          r"$x$", r"$Y$")
    ax2.set_ylim(-0.35, 1.55)
    ax2.legend(loc="upper right")

    fig.tight_layout()
    fig.savefig(SAVE + "fig26-2-cdf-sine.png")
    plt.close(fig)
    print("saved fig26-2-cdf-sine.png")


if __name__ == "__main__":
    fig_squares()
    fig_sine()
