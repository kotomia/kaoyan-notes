"""Figures for §2.6 追加例题 (数形结合, 不同情形)."""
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
    "font.size": 11, "axes.titlesize": 12, "axes.labelsize": 11,
    "legend.fontsize": 9, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "figure.dpi": 150, "savefig.dpi": 200,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
    "mathtext.fontset": "stix", "axes.unicode_minus": False,
})
CURVE = "#2166AC"
ACCENT = "#B2182B"
FILL = "#9ECAE1"
GRAY = "#555555"


def style(ax, title, xl=r"$x$", yl=r"$Y$"):
    ax.set_title(title, fontweight="bold", pad=9)
    ax.set_xlabel(xl); ax.set_ylabel(yl)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.grid(True, ls=":", alpha=0.35)


# ══════════════════════════════════════════════════════════════════
# 例 7:  Y = min{X, 2}, X ~ Exp(λ)
# ══════════════════════════════════════════════════════════════════
def fig_min():
    x = np.linspace(0, 4.2, 400)
    g = np.minimum(x, 2.0)
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.2))
    cases = [(-0.4, "(a) $y_0<0$：曲线全在直线上方，$F_Y=0$", None),
             (1.2, "(b) $0\\leq y_0<2$：区间 $(0,y_0]$", (0, 1.2)),
             (2.8, "(c) $y_0\\geq2$：整条曲线在直线下方，$F_Y=1$", (0, 2.0))]
    for ax, (y0, title, span) in zip(axs, cases):
        ax.plot(x, g, color=CURVE, lw=2.2, label=r"$Y=\min\{X,2\}$")
        ax.axhline(y0, color=ACCENT, lw=1.7, ls="--", label=r"$Y=y_0$")
        if span:
            ax.axvspan(span[0], span[1], color=FILL, alpha=0.38, zorder=0)
        style(ax, title)
        ax.set_ylim(-1, 3.4)
        ax.set_xlim(-0.15, 4.2)
        ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(SAVE + "fig26-3-cdf-min.png")
    plt.close(fig)
    print("saved fig26-3-cdf-min.png")


# ══════════════════════════════════════════════════════════════════
# 例 8:  Y = X^2 (X<1), X^2-1 (X>=1);  support |x|<=3
# ══════════════════════════════════════════════════════════════════
def fig_beyond():
    xa = np.linspace(-3, 1, 400)          # Y = x^2
    xb = np.linspace(1, 3, 400)           # Y = x^2 - 1
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    def draw(ax, y0, title):
        ax.plot(xa, xa ** 2, color=CURVE, lw=2.2)
        ax.plot(xb, xb ** 2 - 1, color=CURVE, lw=2.2, label=r"$Y=g(X)$")
        ax.axhline(y0, color=ACCENT, lw=1.7, ls="--", label=r"$Y=y_0$")
        # x-region on the x<1 branch: |x| <= sqrt(y0) & x<1
        r = np.sqrt(y0)
        lo = max(-3, -r); hi = min(1, r)
        if hi > lo:
            ax.axvspan(lo, hi, color=FILL, alpha=0.35, zorder=0)
        # x>=1 branch: 1 <= x <= sqrt(y0+1)
        rb = np.sqrt(y0 + 1)
        lo2, hi2 = 1, min(3, rb)
        if hi2 > lo2:
            ax.axvspan(lo2, hi2, color="#FDBE85", alpha=0.5, zorder=0)
        style(ax, title)
        ax.set_ylim(-1.2, 10)
        ax.set_xlim(-3.1, 3.1)
        ax.legend(loc="upper center")

    draw(ax1, 0.5, r"(a) $0\leq y_0<1$：前支 $(-\sqrt{y_0},\sqrt{y_0})$，后支 $[1,\sqrt{y_0+1})$")
    draw(ax2, 8.5, r"(b) $8\leq y_0<9$：前支 $(-\sqrt{y_0},1)$，后支占满 $(1,3)$")
    fig.tight_layout()
    fig.savefig(SAVE + "fig26-4-cdf-beyond.png")
    plt.close(fig)
    print("saved fig26-4-cdf-beyond.png")


# ══════════════════════════════════════════════════════════════════
# 例 9:  (2013)  Y = 2 (X<=1), X (1<X<2), 1 (X>=2)
# ══════════════════════════════════════════════════════════════════
def fig_2013():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    # (a) Y = g(X): 分段水平段 + 斜段, 两个质点
    x1 = np.linspace(0, 1, 50); x2 = np.linspace(1, 2, 50); x3 = np.linspace(2, 3, 50)
    ax1.plot(x1, np.full_like(x1, 2), color=CURVE, lw=2.4)
    ax1.plot(x2, x2, color=CURVE, lw=2.4)
    ax1.plot(x3, np.full_like(x3, 1), color=CURVE, lw=2.4)
    ax1.plot([1], [2], "o", color=ACCENT, ms=9, mec="white", mew=1.2, zorder=5)
    ax1.plot([2], [1], "o", color=ACCENT, ms=9, mec="white", mew=1.2, zorder=5)
    ax1.annotate(r"$Y=2$", (0.3, 2.1), color=CURVE)
    ax1.annotate(r"$Y=X$", (1.6, 1.35), color=CURVE)
    ax1.annotate(r"$Y=1$", (2.5, 1.1), color=CURVE)
    style(ax1, r"(a) $Y=g(X)$：$Y=2$、$Y=1$ 处各一质点", r"$X$", r"$Y$")
    ax1.set_ylim(0.4, 2.6); ax1.set_xlim(0, 3)

    # (b) F_Y(y): 两个跳跃
    y = np.linspace(0.4, 3, 400)
    F = np.piecewise(y, [y < 1, (y >= 1) & (y < 2), y >= 2],
                     [0, lambda v: (18 + v ** 3) / 27, 1])
    ax2.plot(y, F, color=CURVE, lw=2.4)
    ax2.plot([1], [(18 + 1) / 27], "o", color=ACCENT, ms=8, mec="white", mew=1.2, zorder=5)
    ax2.plot([2], [26 / 27], "o", color=ACCENT, ms=8, mec="white", mew=1.2, zorder=5)
    ax2.vlines(1, 0, 19 / 27, color=ACCENT, lw=1.4, ls=":")
    ax2.vlines(2, 26 / 27, 1, color=ACCENT, lw=1.4, ls=":")
    ax2.annotate(r"$19/27$", (1.05, 0.15), color=ACCENT)
    ax2.annotate(r"$1/27$", (2.05, 0.9), color=ACCENT)
    style(ax2, r"(b) $F_Y(y)$：$y=1,2$ 处各跳跃一次", r"$y$", r"$F_Y(y)$")
    ax2.set_ylim(-0.05, 1.1); ax2.set_xlim(0.4, 3)

    fig.tight_layout()
    fig.savefig(SAVE + "fig26-5-cdf-2013.png")
    plt.close(fig)
    print("saved fig26-5-cdf-2013.png")


# ══════════════════════════════════════════════════════════════════
# 例 10:  X~N(0,1);  (a) Y={-1,1}  (b) Y=|X|
# ══════════════════════════════════════════════════════════════════
def fig_normal():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    # (a) 退化: 两点
    ax1.plot([-1, -1], [0, 0.854], color=ACCENT, lw=3, solid_capstyle="round",
             label=r"$P(Y=-1)=\Phi(1)\approx0.841$")
    ax1.plot([1, 1], [0, 0.159], color=CURVE, lw=3, solid_capstyle="round",
             label=r"$P(Y=1)=1-\Phi(1)\approx0.159$")
    style(ax1, r"(a) $Y=\{-1,1\}$：两点分布", r"$y$", r"$P$")
    ax1.set_xticks([-1, 1]); ax1.set_ylim(0, 1.0); ax1.set_xlim(-2, 2)
    ax1.legend(loc="upper center")

    # (b) Y=|X|
    x = np.linspace(-2.8, 2.8, 500)
    ax2.plot(x, np.abs(x), color=CURVE, lw=2.2, label=r"$Y=|X|$")
    ax2.axhline(1.5, color=ACCENT, lw=1.7, ls="--", label=r"$Y=y_0$")
    ax2.axvspan(-1.5, 1.5, color=FILL, alpha=0.35, zorder=0)
    ax2.annotate(r"$[-y_0,y_0]$", (0, 0.55), ha="center", color="#1B4F87")
    style(ax2, r"(b) $Y=|X|$：$x$ 范围 $[-y_0,y_0]$", r"$x$", r"$Y$")
    ax2.set_ylim(-0.3, 2.7); ax2.legend(loc="upper center")

    fig.tight_layout()
    fig.savefig(SAVE + "fig26-6-cdf-normal.png")
    plt.close(fig)
    print("saved fig26-6-cdf-normal.png")


# ══════════════════════════════════════════════════════════════════
# 例 11:  (2019)  F(X) ~ U(0,1);  P(F(X) > 1/3) = 2/3
# ══════════════════════════════════════════════════════════════════
def fig_uniform():
    x = np.linspace(0, 2, 400)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.3))

    ax1.plot(x, x ** 2 / 4, color=CURVE, lw=2.2, label=r"$F(x)=x^2/4$")
    ax1.axhline(1 / 3, color=ACCENT, lw=1.7, ls="--", label=r"$E(X)-1=1/3$")
    ax1.axvline(2 / np.sqrt(3), color=GRAY, lw=1.3, ls=":")
    ax1.annotate(r"$x_0=\frac{2}{\sqrt{3}}$", (2 / np.sqrt(3), 0.05),
                 xytext=(2 / np.sqrt(3) + 0.03, 0.1), color=GRAY)
    style(ax1, r"$F(X)>1/3\Rightarrow X>2/\sqrt{3}$", r"$x$", r"$F(x)$")
    ax1.set_ylim(-0.03, 1.05); ax1.set_xlim(0, 2); ax1.legend(loc="lower right")

    u = np.linspace(0, 1, 400)
    ax2.plot([0, 1], [0, 1], color=CURVE, lw=2.2, label=r"$F(X)\sim U(0,1)$")
    ax2.axvspan(1 / 3, 1, color=FILL, alpha=0.4, zorder=0)
    ax2.axvline(1 / 3, color=ACCENT, lw=1.6, ls="--")
    ax2.annotate(r"$P=\frac{2}{3}$", (0.68, 0.35), ha="center", color="#1B4F87")
    style(ax2, r"$P(F(X)>1/3)=1-\frac{1}{3}=\frac{2}{3}$", r"$u$", r"$F_U(u)$")
    ax2.set_xlim(0, 1); ax2.set_ylim(-0.03, 1.05); ax2.legend(loc="upper left")

    fig.tight_layout()
    fig.savefig(SAVE + "fig26-7-cdf-uniform.png")
    plt.close(fig)
    print("saved fig26-7-cdf-uniform.png")


if __name__ == "__main__":
    fig_min()
    fig_beyond()
    fig_2013()
    fig_normal()
    fig_uniform()
