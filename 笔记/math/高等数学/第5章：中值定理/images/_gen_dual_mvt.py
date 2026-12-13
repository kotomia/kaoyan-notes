"""双中值定理（固定分点）— 例题配图。

每幅图：中间顶点 C 把曲线分成两条相邻弦 AC、CB，
两条弦的斜率就是两个中值点的导数。
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

CJK = "Microsoft YaHei"

plt.rcParams.update({
    "font.sans-serif": [CJK, "DejaVu Sans"],
    "font.family": "sans-serif",
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.06,
})

SAVE = "笔记/math/高等数学/第5章：中值定理/images/"

C_CURVE = "#0072B2"
C_CHORD = "#D55E00"   # 左弦
C_CHORD2 = "#CC79A7"  # 右弦
C_TAN = "#009E73"
C_PT = "#333333"
C_AUX = "#999999"


def bare(ax, xlabel="$x$", ylabel="$y$", title=None):
    ax.grid(False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#888888")
    ax.spines["bottom"].set_color("#888888")
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontfamily(CJK)
        lab.set_color("#666666")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title, fontweight="bold", pad=10, fontfamily=CJK)


def dot(ax, x, y, color=C_PT, ms=7.5):
    ax.plot(x, y, "o", color=color, ms=ms, mec="white", mew=1.1, zorder=12)


def seg(ax, x0, y0, x1, y1, color=C_CHORD, ls="-", lw=2.3, label=None, z=7):
    ax.plot([x0, x1], [y0, y1], color=color, ls=ls, lw=lw, zorder=z, label=label)


def tan_at(ax, x, y, slope, half, color=C_TAN, label=None, lw=1.9):
    xs = np.linspace(x - half, x + half, 40)
    ax.plot(xs, slope * (xs - x) + y, color=color, lw=lw, zorder=9, label=label)


def tag(ax, x, y, s, color=C_PT, dx=8, dy=10, fs=10):
    ax.annotate(s, xy=(x, y), xytext=(dx, dy), textcoords="offset points",
                color=color, fontsize=fs, fontweight="bold",
                fontfamily=CJK, zorder=14)


def legend(ax, loc="best", fs=8.4, ncol=1, bbox=None):
    kw = {}
    if bbox is not None:
        kw["bbox_to_anchor"] = bbox
    ax.legend(loc=loc, frameon=False, fontsize=fs, ncol=ncol,
              prop=matplotlib.font_manager.FontProperties(family=CJK, size=fs),
              **kw)


# ───────── 例 1：f(-1)=f(1)，两弦斜率之和为 0 ─────────
def fig_dm_ex1():
    f = lambda t: t ** 2
    fp = lambda t: 2 * t
    A, C, B = (-1.0, 1.0), (0.0, 0.0), (1.0, 1.0)
    xi1, xi2 = -0.5, 0.5

    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    x = np.linspace(-1, 1, 400)
    ax.plot(x, f(x), color=C_CURVE, lw=2.4, zorder=5, label="$y=f(x)$")

    seg(ax, *A, *C, color=C_CHORD, label="弦 $AC$: 斜率 $=f(0)-f(-1)$")
    seg(ax, *C, *B, color=C_CHORD2, label="弦 $CB$: 斜率 $=f(1)-f(0)$")

    tan_at(ax, xi1, f(xi1), -1.0, 0.32, label="$f'(\\xi_1)=-1$")
    tan_at(ax, xi2, f(xi2), 1.0, 0.32, color="#882255", label="$f'(\\xi_2)=+1$")

    dot(ax, *A); dot(ax, *B); dot(ax, *C, C_PT)
    dot(ax, xi1, f(xi1), C_TAN); dot(ax, xi2, f(xi2), "#882255")
    tag(ax, *A, "$A$", dx=-16, dy=-14)
    tag(ax, *B, "$B$", dx=6, dy=-14)
    tag(ax, *C, "$C=(0,f(0))$", dx=-30, dy=8, fs=9.5)
    tag(ax, xi1, f(xi1), "$\\xi_1$", color=C_TAN, dx=-16, dy=-14, fs=9.5)
    tag(ax, xi2, f(xi2), "$\\xi_2$", color="#882255", dx=4, dy=-14, fs=9.5)

    ax.axhline(1, color=C_AUX, ls=":", lw=1.0, zorder=1)
    ax.set_xlim(-1.18, 1.18)
    ax.set_ylim(-0.18, 1.42)
    bare(ax, ylabel="$y$", title="例 1：两弦斜率相反，和为零")
    legend(ax, loc="upper center", fs=8.0, ncol=2, bbox=(0.5, -0.22))
    fig.tight_layout(); fig.savefig(SAVE + "fig-dm-ex1.png"); plt.close(fig)


# ───────── 例 2：两弦斜率之积为 -1 ─────────
def fig_dm_ex2():
    f = lambda t: (5 * t ** 2 - 7 * t) / 6
    fp = lambda t: (10 * t - 7) / 6
    A, C, B = (-1.0, 2.0), (0.0, 0.0), (2.0, 1.0)
    xi, eta = -0.5, 1.0

    fig, ax = plt.subplots(figsize=(5.6, 3.8))
    x = np.linspace(-1, 2, 400)
    ax.plot(x, f(x), color=C_CURVE, lw=2.4, zorder=5, label="$y=f(x)$")

    seg(ax, *A, *C, color=C_CHORD, label="弦 $AC$: 斜率 $=-\\dfrac{a}{b}=-2$")
    seg(ax, *C, *B, color=C_CHORD2, label="弦 $CB$: 斜率 $=\\dfrac{b}{a}=\\dfrac{1}{2}$")

    tan_at(ax, xi, f(xi), -2.0, 0.3, label="$f'(\\xi)=-2$")
    tan_at(ax, eta, f(eta), 0.5, 0.4, color="#882255", label="$f'(\\eta)=\\dfrac{1}{2}$")

    dot(ax, *A); dot(ax, *B); dot(ax, *C, C_PT)
    dot(ax, xi, f(xi), C_TAN); dot(ax, eta, f(eta), "#882255")
    tag(ax, *A, "$A(-b,a)$", dx=-8, dy=8, fs=9.5)
    tag(ax, *B, "$B(a,b)$", dx=-4, dy=10, fs=9.5)
    tag(ax, *C, "$C=(0,0)$", dx=10, dy=-18, fs=9.5)
    tag(ax, xi, f(xi), "$\\xi$", color=C_TAN, dx=-18, dy=-6, fs=9.5)
    tag(ax, eta, f(eta), "$\\eta$", color="#882255", dx=4, dy=10, fs=9.5)

    ax.axhline(0, color=C_AUX, ls=":", lw=1.0, zorder=1)
    ax.set_xlim(-1.2, 2.2)
    ax.set_ylim(-0.8, 2.35)
    bare(ax, ylabel="$y$", title="例 2：两弦斜率之积为 $-1$")
    legend(ax, loc="upper center", fs=8.0, ncol=2, bbox=(0.5, -0.22))
    fig.tight_layout(); fig.savefig(SAVE + "fig-dm-ex2.png"); plt.close(fig)


# ───────── 例 3：F(0)=F(1)=0，两弦斜率相反 ─────────
def fig_dm_ex3():
    F = lambda t: t ** 2 - t
    Fp = lambda t: 2 * t - 1
    A, C, B = (0.0, 0.0), (0.5, -0.25), (1.0, 0.0)
    xi, eta = 0.25, 0.75

    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    x = np.linspace(0, 1, 400)
    ax.plot(x, F(x), color=C_CURVE, lw=2.4, zorder=5,
            label="$F(x)=f(x)-\\dfrac{x^3}{3}$")

    seg(ax, *A, *C, color=C_CHORD, label="弦 $AC$: 斜率 $=2F(\\frac{1}{2})$")
    seg(ax, *C, *B, color=C_CHORD2, label="弦 $CB$: 斜率 $=-2F(\\frac{1}{2})$")

    tan_at(ax, xi, F(xi), -0.5, 0.2, label="$F'(\\xi)=-\\dfrac{1}{2}$")
    tan_at(ax, eta, F(eta), 0.5, 0.2, color="#882255", label="$F'(\\eta)=\\dfrac{1}{2}$")

    dot(ax, *A); dot(ax, *B); dot(ax, *C, C_PT)
    dot(ax, xi, F(xi), C_TAN); dot(ax, eta, F(eta), "#882255")
    tag(ax, *A, "$0$", dx=-14, dy=-14)
    tag(ax, *B, "$1$", dx=4, dy=-14)
    tag(ax, *C, "$C=(\\frac{1}{2},F(\\frac{1}{2}))$", dx=-8, dy=-20, fs=9.5)
    tag(ax, xi, F(xi), "$\\xi$", color=C_TAN, dx=-16, dy=-6, fs=9.5)
    tag(ax, eta, F(eta), "$\\eta$", color="#882255", dx=4, dy=-6, fs=9.5)

    ax.axhline(0, color=C_AUX, ls=":", lw=1.0, zorder=1)
    ax.set_xlim(-0.06, 1.06)
    ax.set_ylim(-0.37, 0.17)
    bare(ax, ylabel="$F(x)$", title="例 3：先消去 $x^2$，两弦斜率相反")
    legend(ax, loc="upper center", fs=7.8, ncol=2, bbox=(0.5, -0.22))
    fig.tight_layout(); fig.savefig(SAVE + "fig-dm-ex3.png"); plt.close(fig)


if __name__ == "__main__":
    for fn in (fig_dm_ex1, fig_dm_ex2, fig_dm_ex3):
        fn()
        print("ok:", fn.__name__)
