"""Regenerate Chapter 4 figures — v5 research-quality (SciencePlots + seaborn + palette rotation)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np
import os
import scienceplots
import seaborn as sns

# ═══════════════ LAYER 1: SciencePlots Baseline ═══════════════
plt.style.use(['science', 'no-latex'])

# ═══════════════ LAYER 2: Seaborn Fine Control ═══════════════
sns.set_context("paper", font_scale=1.1)
sns.despine(offset=10)

# ═══════════════ CJK Font Fix (SciencePlots sets serif; override) ═══════════════
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "font.serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.fonttype": "none",
    "path.simplify_threshold": 0,
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})

SAVE = __file__.rsplit(os.sep, 1)[0] + os.sep

# ═══════════════ LAYER 3: 6 Palettes (rotate per figure) ═══════════════
PALETTES = [
    {"name": "Okabe-Ito",    "CURVE": "#E69F00", "ACCENT": "#56B4E9", "AUX": "#009E73", "EMPH": "#F0E442", "BLUE2": "#0072B2", "PINK": "#CC79A7", "DARK": "#000000"},
    {"name": "Tol Bright",   "CURVE": "#4477AA", "ACCENT": "#EE6677", "AUX": "#228833", "EMPH": "#CCBB44", "BLUE2": "#66CCEE", "PINK": "#AA3377", "DARK": "#BBBBBB"},
    {"name": "Tol Muted",    "CURVE": "#332288", "ACCENT": "#CC6677", "AUX": "#117733", "EMPH": "#DDCC77", "BLUE2": "#88CCEE", "PINK": "#AA4499", "DARK": "#882255"},
    {"name": "Seaborn CB",   "CURVE": "#0173B2", "ACCENT": "#DE8F05", "AUX": "#029E73", "EMPH": "#D55E00", "BLUE2": "#56B4E9", "PINK": "#CC78BC", "DARK": "#949494"},
    {"name": "Seaborn Deep", "CURVE": "#4C72B0", "ACCENT": "#DD8452", "AUX": "#55A868", "EMPH": "#C44E52", "BLUE2": "#8172B3", "PINK": "#937860", "DARK": "#8C8C8C"},
    {"name": "Seaborn Muted","CURVE": "#4878D0", "ACCENT": "#EE854A", "AUX": "#6ACC64", "EMPH": "#D65F5F", "BLUE2": "#956CB4", "PINK": "#8C613C", "DARK": "#7C7C7C"},
]

GRAY  = "#444444"
LGRAY = "#AAAAAA"
GRID_A = 0.20
_palette_idx = [0]

def next_palette():
    p = PALETTES[_palette_idx[0] % len(PALETTES)]
    _palette_idx[0] += 1
    return p


def style_ax(ax, title, xlabel=r"$x$", ylabel=r"$y$"):
    ax.set_title(title, fontweight="bold", pad=14, fontsize=13)
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)
    ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.30)
    ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.30)
    ax.grid(True, ls=":", alpha=GRID_A)


def mark_point(ax, x, y, label, color, offset=(18, 18), fontsize=10, marker="o"):
    ax.plot(x, y, marker, color=color, ms=9, mec="white", mew=1.2, zorder=10)
    ax.annotate(label, xy=(x, y), xytext=offset, textcoords="offset points",
                fontsize=fontsize, fontweight="bold", color=color,
                arrowprops=dict(arrowstyle="->", color=color, lw=1.1,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=color, alpha=0.88))


# ═══════════════ Fig 5.6: y=(1-x^2)^3 ═══════════════
def gen_5_6():
    P = next_palette()
    fig, ax = plt.subplots(figsize=(7.0, 4.8))

    x = np.linspace(-1.8, 1.8, 1000)
    y = (1 - x**2)**3
    ax.plot(x, y, color=P["CURVE"], lw=2.0, zorder=5, label=r"$y=(1-x^2)^3$")

    mark_point(ax, 0, 1, r"极大值 $(0,1)$", P["ACCENT"], offset=(24, -20))

    xi = 1 / np.sqrt(5); yi = (1 - xi**2)**3  # = 64/125
    mark_point(ax,  xi, yi, r"拐点 $(\frac{1}{\sqrt{5}},\frac{64}{125})$", P["AUX"], offset=(42, 34), fontsize=9)
    mark_point(ax, -xi, yi, r"拐点 $(-\frac{1}{\sqrt{5}},\frac{64}{125})$", P["AUX"], offset=(-72, 34), fontsize=9)
    mark_point(ax,  1, 0, r"拐点 $(1,0)$", P["EMPH"], offset=(28, -28), marker="D")
    mark_point(ax, -1, 0, r"拐点 $(-1,0)$", P["EMPH"], offset=(-66, -28), marker="D")

    ax.set_xlim(-1.95, 1.95); ax.set_ylim(-1.05, 1.38)
    style_ax(ax, r"$y=(1-x^2)^3$ 的图像（偶函数）")
    ax.legend(loc="upper right", frameon=False, fontsize=10)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-6-poly-bell.png")
    plt.close(fig)
    print(f"  fig5-6 [{P['name']}]")


# ═══════════════ Fig 5.8: y=x^x ═══════════════
def gen_5_8():
    P = next_palette()
    fig, ax = plt.subplots(figsize=(7.0, 4.8))

    x = np.linspace(0.012, 3.5, 1000)
    y = x**x
    ax.plot(x, y, color=P["CURVE"], lw=2.0, zorder=5, label=r"$y=x^x\;(x>0)$")

    # 空心点: limit at 0+
    ax.plot(0, 1, "o", color=P["CURVE"], ms=10, mfc="white", mec=P["CURVE"], mew=2.0, zorder=9)
    ax.text(0.18, 1.02, r"$\lim_{x\to 0^+}x^x=1$", fontsize=10, color=P["CURVE"], va="bottom",
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=P["CURVE"], alpha=0.88))

    # 极小值
    xe = 1 / np.e; ye = xe**xe
    mark_point(ax, xe, ye, r"极小值 $(\frac{1}{e},\,e^{-1/e})$", P["ACCENT"], offset=(46, -26), fontsize=9.5)

    # 凹凸性
    ax.text(2.5, 10.2, r"恒有 $y''>0$，处处凹", fontsize=10.5, color=GRAY, ha="center",
            bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=GRAY, alpha=0.82))

    ax.set_xlim(-0.2, 3.7); ax.set_ylim(0.3, 13)
    style_ax(ax, r"$y=x^x\;(x>0)$ 的图像")
    ax.legend(loc="upper left", frameon=False, fontsize=10)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-8-x-to-x.png")
    plt.close(fig)
    print(f"  fig5-8 [{P['name']}]")


# ═══════════════ Fig 5.9: y=e^x/x ═══════════════
def gen_5_9():
    P = next_palette()
    fig, ax = plt.subplots(figsize=(7.5, 5.2))

    xL = np.linspace(-4.0, -0.06, 800)
    xR = np.linspace(0.06, 4.5, 800)
    ax.plot(xL, np.exp(xL) / xL, color=P["CURVE"], lw=2.0, zorder=5)
    ax.plot(xR, np.exp(xR) / xR, color=P["CURVE"], lw=2.0, zorder=5, label=r"$y=e^x/x$")

    # 铅直渐近线 x=0
    ax.axvline(x=0, color=P["ACCENT"], lw=1.6, ls=(0, (5, 4)), alpha=0.80, zorder=4,
               label=r"铅直渐近线 $x=0$")

    # 水平渐近线 y=0 (x->-inf)
    xh = np.linspace(-4.3, -1.2, 100)
    ax.plot(xh, np.zeros_like(xh), "--", color=P["AUX"], lw=1.6, alpha=0.80, zorder=4,
            label=r"水平渐近线 $y=0$")

    # 极小值
    mark_point(ax, 1, np.e, r"极小值 $(1,\,e)$", P["ACCENT"], offset=(46, -22), fontsize=10)

    # 凹凸区间
    ax.text(-3.2, -3.5, r"$x<0$: $y''<0$ 凸", fontsize=10, color=P["EMPH"],
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=P["EMPH"], alpha=0.86))
    ax.text(3.0, 8.5, r"$x>0$: $y''>0$ 凹", fontsize=10, color=P["CURVE"],
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=P["CURVE"], alpha=0.86))

    ax.set_xlim(-4.3, 4.8); ax.set_ylim(-16, 18)
    style_ax(ax, r"$y=e^x/x$ 的图像")
    ax.legend(loc="upper left", frameon=True, framealpha=0.88, fontsize=9, edgecolor=LGRAY)

    fig.tight_layout(pad=0.5)
    fig.savefig(SAVE + "fig5-9-ex-over-x.png")
    plt.close(fig)
    print(f"  fig5-9 [{P['name']}]")


# ═══════════════ Fig 5.10: r=sin²θ Cartesian ═══════════════
def gen_5_10():
    P = next_palette()
    fig, ax = plt.subplots(figsize=(7.0, 4.6))

    th = np.linspace(0, np.pi, 800)
    r = np.sin(th)**2
    ax.plot(th, r, color=P["CURVE"], lw=2.0, zorder=5, label=r"$r=\sin^2\theta$")

    mark_point(ax, np.pi/2, 1, r"极大值 $(\pi/2,\,1)$", P["ACCENT"], offset=(28, -22), fontsize=10)
    mark_point(ax, np.pi/4, 0.5, r"拐点 $(\pi/4,\,1/2)$", P["AUX"], offset=(40, 32), fontsize=9.5)
    mark_point(ax, 3*np.pi/4, 0.5, r"拐点 $(3\pi/4,\,1/2)$", P["AUX"], offset=(-78, 32), fontsize=9.5)

    ax.set_xticks([0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi])
    ax.set_xticklabels(["0", r"$\pi/4$", r"$\pi/2$", r"$3\pi/4$", r"$\pi$"])
    ax.set_xlim(-0.1, np.pi + 0.1); ax.set_ylim(-0.05, 1.18)
    style_ax(ax, r"$r=\sin^2\theta$ 的直角坐标图像", xlabel=r"$\theta$", ylabel=r"$r$")
    ax.legend(loc="upper right", frameon=False, fontsize=10)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-10-sin2theta-cartesian.png")
    plt.close(fig)
    print(f"  fig5-10 [{P['name']}]")


# ═══════════════ Fig 5.11: r=sin²θ Polar ═══════════════
def gen_5_11():
    P = next_palette()
    fig, ax = plt.subplots(figsize=(6.5, 6.5), subplot_kw={'projection': 'polar'})

    th = np.linspace(0, np.pi, 600)
    r = np.sin(th)**2
    ax.plot(th, r, color=P["CURVE"], lw=2.2, zorder=5, label=r"$r=\sin^2\theta$")
    ax.fill(th, r, alpha=0.10, color=P["CURVE"])

    # 最远点
    ax.plot(np.pi/2, 1, "o", color=P["ACCENT"], ms=10, zorder=10)
    ax.annotate(r"$(\pi/2,\,1)$", xy=(np.pi/2, 1), xytext=(24, 18),
                textcoords="offset points", fontsize=11, fontweight="bold", color=P["ACCENT"],
                arrowprops=dict(arrowstyle="->", color=P["ACCENT"], lw=1.2, connectionstyle="arc3,rad=0.3"),
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=P["ACCENT"], alpha=0.90))

    ax.set_title(r"$r=\sin^2\theta$ 的极坐标图像", fontweight="bold", pad=20, fontsize=14)
    ax.set_rlim(0, 1.15)
    ax.grid(True, ls=":", alpha=0.25)
    ax.legend(loc="upper right", frameon=False, fontsize=10, bbox_to_anchor=(1.30, 1.08))

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-11-sin2theta-polar.png")
    plt.close(fig)
    print(f"  fig5-11 [{P['name']}]")


# ═══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    _palette_idx[0] = 0
    print("Regenerating Chapter 4 figures (v5 research-quality)...")
    gen_5_6()
    gen_5_8()
    gen_5_9()
    gen_5_10()
    gen_5_11()
    print("Done — 5 figures regenerated.")
