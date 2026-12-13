"""Generate Figures 5-6, 5-8, 5-9, 5-10, 5-11 for Note 4: 最值、函数作图与曲率."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

try:
    import scienceplots
    plt.style.use(['science', 'no-latex'])
except ImportError:
    pass
import seaborn as sns

sns.set_context("paper", font_scale=1.1)
sns.despine(offset=10)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "mathtext.fontset": "stix", "axes.unicode_minus": False,
    "pdf.fonttype": 42, "ps.fonttype": 42,
    "figure.dpi": 150, "savefig.dpi": 300,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
})

import os
SAVE = os.path.dirname(os.path.abspath(__file__)) + os.sep

# ═══════════════ Palettes (cycling) ═══════════════
P_OKABE  = ['#E69F00','#56B4E9','#009E73','#F0E442','#0072B2','#D55E00','#CC79A7','#000000']
P_BRIGHT = ['#4477AA','#EE6677','#228833','#CCBB44','#66CCEE','#AA3377','#BBBBBB']
P_MUTED  = ['#332288','#88CCEE','#44AA99','#117733','#DDCC77','#CC6677','#AA4499','#882255']
P_CB     = sns.color_palette("colorblind").as_hex()
P_DEEP   = sns.color_palette("deep").as_hex()

GRAY  = "#555555"
LGRAY = "#AAAAAA"
GRID_A = 0.22

def style_ax(ax, title, xl=r"$x$", yl=r"$y$"):
    ax.set_title(title, fontweight="bold", pad=12)
    ax.set_xlabel(xl); ax.set_ylabel(yl)
    ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.45)
    ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.45)
    ax.grid(True, ls=":", alpha=GRID_A)

def mk(ax, x, y, label, color, offset=(18,18)):
    ax.plot(x, y, "o", color=color, ms=10, mec="white", mew=1.2, zorder=10)
    ax.annotate(label, xy=(x, y), xytext=offset, textcoords="offset points",
                fontsize=10.5, fontweight="bold", color=color,
                arrowprops=dict(arrowstyle="->", color=color, lw=1.0,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=color, alpha=0.88))


# ═══════════════════════════════════════════════════════════════════
#  Fig 5-6: y = (1-x^2)^3 — Okabe-Ito
# ═══════════════════════════════════════════════════════════════════
def fig5_6():
    P = P_OKABE
    fig, ax = plt.subplots(figsize=(7, 4.8))

    # Left half (x <= 0) already included via full range
    x = np.linspace(-1.8, 1.8, 800)
    y = (1 - x**2)**3
    ax.plot(x, y, color=P[0], lw=2.0, zorder=5, label=r"$y=(1-x^2)^3$")

    # Max at x=0
    mk(ax, 0, 1, "极大值 $(0,1)$", color=P[1], offset=(25, -18))

    # Inflection points at x=±1/√5
    xip = 1/np.sqrt(5)
    yip = (1 - xip**2)**3  # = (4/5)^3 = 64/125 ≈ 0.512
    mk(ax, xip, yip, r"拐点 $(\frac{1}{\sqrt{5}},\frac{64}{125})$", color=P[2], offset=(35, 25))
    mk(ax, -xip, yip, r"拐点 $(-\frac{1}{\sqrt{5}},\frac{64}{125})$", color=P[2], offset=(-75, 25))

    # x-axis intersections at x=±1
    ax.plot(1, 0, "D", color=P[3], ms=9, mec="white", mew=1.2, zorder=10)
    ax.plot(-1, 0, "D", color=P[3], ms=9, mec="white", mew=1.2, zorder=10)
    ax.annotate("$(1,0)$\n拐点", xy=(1, 0), xytext=(25, -30),
                textcoords="offset points", fontsize=10, fontweight="bold", color=P[3],
                arrowprops=dict(arrowstyle="->", color=P[3], lw=1.0,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=P[3], alpha=0.88))
    ax.annotate("$(-1,0)$\n拐点", xy=(-1, 0), xytext=(-65, -30),
                textcoords="offset points", fontsize=10, fontweight="bold", color=P[3],
                arrowprops=dict(arrowstyle="->", color=P[3], lw=1.0,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=P[3], alpha=0.88))

    # Concavity annotation
    ax.text(-0.8, 0.22, r"$|x|<\frac{1}{\sqrt{5}}$: 凸", fontsize=9, color=GRAY)
    ax.text(0.45, 0.42, r"$\frac{1}{\sqrt{5}}<|x|<1$: 凹", fontsize=9, color=GRAY)
    ax.text(1.35, -0.5, r"$|x|>1$: 凸", fontsize=9, color=GRAY)

    ax.set_xlim(-1.95, 1.95); ax.set_ylim(-0.9, 1.25)
    style_ax(ax, "图 5.6  $y=(1-x^2)^3$ 的图像（偶函数）")
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(SAVE + "fig5-6-poly-bell.png")
    plt.close(fig)
    print("Saved fig5-6-poly-bell.png")


# ═══════════════════════════════════════════════════════════════════
#  Fig 5-8: y = x^x (x>0) — Tol Bright
# ═══════════════════════════════════════════════════════════════════
def fig5_8():
    P = P_BRIGHT
    fig, ax = plt.subplots(figsize=(7, 4.8))

    x = np.linspace(0.02, 3.5, 800)
    y = x**x
    ax.plot(x, y, color=P[0], lw=2.0, zorder=5, label=r"$y=x^x\;(x>0)$")

    # Limit as x→0+
    ax.plot(0, 1, "o", color=P[0], ms=9, mfc="white", mec=P[0], mew=2.0, zorder=9)
    ax.annotate(r"$\lim_{x\to 0^+} x^x = 1$", xy=(0, 1), xytext=(55, 5),
                textcoords="offset points", fontsize=9.5, color=P[0],
                arrowprops=dict(arrowstyle="->", color=P[0], lw=1.0,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=P[0], alpha=0.88))

    # Minimum at x=1/e
    xe = 1/np.e
    ye = xe**xe
    mk(ax, xe, ye, r"极小值 $(\frac{1}{e}, e^{-1/e})$", color=P[1], offset=(35, -22))

    ax.set_xlim(-0.2, 3.7); ax.set_ylim(0.4, 12)
    style_ax(ax, r"图 5.8  $y=x^x\;(x>0)$ 的图像")
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(SAVE + "fig5-8-x-to-x.png")
    plt.close(fig)
    print("Saved fig5-8-x-to-x.png")


# ═══════════════════════════════════════════════════════════════════
#  Fig 5-9: y = e^x / x — Tol Muted
# ═══════════════════════════════════════════════════════════════════
def fig5_9():
    P = P_MUTED
    fig, ax = plt.subplots(figsize=(7.5, 5.0))

    # Left branch: x < 0
    xL = np.linspace(-4.0, -0.08, 600)
    yL = np.exp(xL) / xL
    ax.plot(xL, yL, color=P[0], lw=2.0, zorder=5)

    # Right branch: x > 0
    xR = np.linspace(0.08, 4.5, 600)
    yR = np.exp(xR) / xR
    ax.plot(xR, yR, color=P[0], lw=2.0, zorder=5,
            label=r"$y=\frac{e^x}{x}$")

    # Vertical asymptote x=0
    ax.axvline(x=0, color=P[1], lw=1.5, ls=(0, (5, 3)), alpha=0.8, zorder=4,
               label=r"铅直渐近线 $x=0$")

    # Horizontal asymptote y=0 (x→-∞)
    xh = np.linspace(-4.2, -1.5, 100)
    ax.plot(xh, np.zeros_like(xh), color=P[2], lw=1.5, ls="--", alpha=0.8, zorder=4,
            label=r"水平渐近线 $y=0$ ($x\to-\infty$)")

    # Minimum at x=1
    mk(ax, 1, np.e, r"极小值 $(1,e)$", color=P[1], offset=(40, -20))

    # Annotations
    ax.annotate(r"$y\to +\infty$", xy=(0.15, 14), fontsize=9, color=GRAY, fontstyle="italic")
    ax.annotate(r"$y\to -\infty$", xy=(-0.35, -14), fontsize=9, color=GRAY, fontstyle="italic")
    ax.annotate(r"$x<0$: 凸 ($y''<0$)", xy=(-2.8, -0.35), fontsize=9.5, color=P[3],
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=P[3], alpha=0.88))
    ax.annotate(r"$x>0$: 凹 ($y''>0$)", xy=(2.5, 5), fontsize=9.5, color=P[4],
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=P[4], alpha=0.88))

    ax.set_xlim(-4.3, 4.8); ax.set_ylim(-15, 16)
    style_ax(ax, r"图 5.9  $y=\frac{e^x}{x}$ 的图像")
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8.5, edgecolor=LGRAY)
    fig.tight_layout()
    fig.savefig(SAVE + "fig5-9-ex-over-x.png")
    plt.close(fig)
    print("Saved fig5-9-ex-over-x.png")


# ═══════════════════════════════════════════════════════════════════
#  Fig 5-10: r = sin²θ (Cartesian: θ vs r) — Seaborn Colorblind
# ═══════════════════════════════════════════════════════════════════
def fig5_10():
    P = P_CB
    fig, ax = plt.subplots(figsize=(7, 4.5))

    theta = np.linspace(0, np.pi, 600)
    r = np.sin(theta)**2
    ax.plot(theta, r, color=P[0], lw=2.0, zorder=5, label=r"$r=\sin^2\theta$")

    # Max at θ=π/2
    mk(ax, np.pi/2, 1, r"极大值 $(\frac{\pi}{2},1)$", color=P[1], offset=(30, -22))

    # Inflection points at θ=π/4 and 3π/4
    mk(ax, np.pi/4, 0.5, r"拐点 $(\frac{\pi}{4},\frac{1}{2})$", color=P[2], offset=(35, 28))
    mk(ax, 3*np.pi/4, 0.5, r"拐点 $(\frac{3\pi}{4},\frac{1}{2})$", color=P[2], offset=(-85, 28))

    # π-label on axis
    ax.set_xticks([0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi])
    ax.set_xticklabels(["0", r"$\frac{\pi}{4}$", r"$\frac{\pi}{2}$",
                        r"$\frac{3\pi}{4}$", r"$\pi$"])

    ax.set_xlim(-0.1, np.pi+0.1); ax.set_ylim(-0.05, 1.15)
    style_ax(ax, r"图 5.10  $r=\sin^2\theta$ 的直角坐标图像", xl=r"$\theta$", yl=r"$r$")
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(SAVE + "fig5-10-sin2theta-cartesian.png")
    plt.close(fig)
    print("Saved fig5-10-sin2theta-cartesian.png")


# ═══════════════════════════════════════════════════════════════════
#  Fig 5-11: r = sin²θ (Polar) — Seaborn Deep
# ═══════════════════════════════════════════════════════════════════
def fig5_11():
    P = P_DEEP
    fig, ax = plt.subplots(figsize=(6.5, 6.5), subplot_kw={'projection': 'polar'})

    theta = np.linspace(0, np.pi, 500)
    r = np.sin(theta)**2

    ax.plot(theta, r, color=P[0], lw=2.2, zorder=5, label=r"$r=\sin^2\theta$")
    ax.fill(theta, r, alpha=0.12, color=P[0])

    # Mark key points
    ax.plot(0, 0, "o", color=P[1], ms=9, zorder=10)
    ax.plot(np.pi/2, 1, "o", color=P[1], ms=9, zorder=10)
    ax.annotate(r"$(\frac{\pi}{2},1)$", xy=(np.pi/2, 1), xytext=(20, 18),
                textcoords="offset points", fontsize=10, fontweight="bold", color=P[1],
                arrowprops=dict(arrowstyle="->", color=P[1], lw=1.0,
                                connectionstyle="arc3,rad=0.3"),
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=P[1], alpha=0.90))

    ax.set_title(r"图 5.11  $r=\sin^2\theta$ 的极坐标图像", fontweight="bold", pad=18, fontsize=14)
    ax.set_rlim(0, 1.15)
    ax.grid(True, ls=":", alpha=0.3)
    ax.legend(loc="upper right", frameon=False, fontsize=9,
              bbox_to_anchor=(1.35, 1.1))

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-11-sin2theta-polar.png")
    plt.close(fig)
    print("Saved fig5-11-sin2theta-polar.png")


if __name__ == "__main__":
    fig5_6()
    fig5_8()
    fig5_9()
    fig5_10()
    fig5_11()
    print("Done — all 5 figures saved.")
