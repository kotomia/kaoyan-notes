"""拉格朗日中值定理几何意义 — 例题配图（无网格）。

每幅图的核心：把某一个点的导数画成某一条弦的斜率。
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

CJK = "Microsoft YaHei"

plt.rcParams.update({
    "font.sans-serif": [CJK, "DejaVu Sans"],
    "font.family": "sans-serif",
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
    "svg.fonttype": "none",
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.06,
})

SAVE = "笔记/math/高等数学/第5章：中值定理/images/"

C_CURVE = "#0072B2"   # 曲线
C_CHORD = "#D55E00"   # 弦
C_TAN   = "#009E73"   # 切线
C_PT    = "#333333"   # 定点 / 文字
C_AUX   = "#999999"   # 辅助线
C_FILL  = "#56B4E9"   # 阴影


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


def dot(ax, x, y, color=C_PT, ms=8):
    ax.plot(x, y, "o", color=color, ms=ms, mec="white", mew=1.2, zorder=12)


def seg(ax, x0, y0, x1, y1, color=C_CHORD, ls="--", lw=1.8, label=None, z=6):
    ax.plot([x0, x1], [y0, y1], color=color, ls=ls, lw=lw, zorder=z, label=label)


def tan_at(ax, x, f, fpr, half=0.6, color=C_TAN, label=None, lw=2.3):
    y = f(x)
    xs = np.linspace(x - half, x + half, 50)
    ax.plot(xs, fpr(x) * (xs - x) + y, color=color, lw=lw, zorder=9, label=label)


def tag(ax, x, y, s, color=C_PT, dx=8, dy=10, fs=10.5):
    ax.annotate(s, xy=(x, y), xytext=(dx, dy), textcoords="offset points",
                color=color, fontsize=fs, fontweight="bold",
                fontfamily=CJK, zorder=14)


def legend(ax, loc="lower right", fs=9.5):
    ax.legend(loc=loc, frameon=False, fontsize=fs,
              prop=fm.FontProperties(family=CJK, size=fs))


# ────────────────────────────── 核心思想 ──────────────────────────────
def fig_idea():
    a, b, fa, fb = 0.5, 3.5, 1.0, 2.4
    m = (fb - fa) / (b - a)
    f = lambda x: 0.42 * (x - 2.0) ** 3 + m * (x - a) + fa
    fp = lambda x: 1.26 * (x - 2.0) ** 2 + m
    xi = 2.0

    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    x = np.linspace(a, b, 400)
    ax.plot(x, f(x), color=C_CURVE, lw=2.4, zorder=5, label="$y=f(x)$")

    xs = np.linspace(a - 0.15, b + 0.15, 50)
    ax.plot(xs, m * (xs - a) + fa, color=C_CHORD, ls="--", lw=1.8, zorder=4,
            label="弦 $AB$ 的斜率 $=\\frac{f(b)-f(a)}{b-a}$")

    tan_at(ax, xi, f, fp, half=0.85, label="切线斜率 $=f'(\\xi)$")

    dot(ax, a, fa); dot(ax, b, fb); dot(ax, xi, f(xi), C_TAN)
    tag(ax, a, fa, "$A$", dx=-16, dy=-16)
    tag(ax, b, fb, "$B$", dx=8, dy=-14)
    tag(ax, xi, f(xi), "$\\xi$", color=C_TAN, dx=-6, dy=-24)

    ax.axvline(xi, color=C_AUX, ls=":", lw=1.0, zorder=1)
    ax.set_xlim(a - 0.4, b + 0.4)
    ax.set_ylim(0.3, 3.1)
    bare(ax, title="把某点的导数看作某条弦的斜率")
    legend(ax, loc="upper left")
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-idea.png"); plt.close(fig)


# ────────────────────────────── 例 1（min 型） ──────────────────────────────
def fig_ex_min():
    f = lambda t: t ** 2 - t
    fp = lambda t: 2 * t - 1
    m = -0.25            # m = min f = f(1/2)
    c = 0.5
    xi1, xi2 = 0.25, 0.75   # f'(xi1) = m/c, f'(xi2) = -m/(1-c)
    xi = 0.375              # f'(xi) = m

    fig, ax = plt.subplots(figsize=(6.8, 4.2))
    x = np.linspace(0, 1, 400)
    ax.plot(x, f(x), color=C_CURVE, lw=2.4, zorder=5,
            label="$f$: $f(0)=f(1)=0$, $f''>0$")
    ax.axhline(0, color=C_AUX, ls=":", lw=1.0, zorder=1)

    seg(ax, 0, 0, c, m, color=C_CHORD, z=6,
        label="弦 $[0,c]$: 斜率 $=m/c<m$")
    seg(ax, c, m, 1, 0, color="#AA4499", z=6,
        label="弦 $[c,1]$: 斜率 $=-m/(1-c)>m$")

    tan_at(ax, xi1, f, fp, half=0.14, color=C_CHORD, lw=2.0)
    tan_at(ax, xi2, f, fp, half=0.14, color="#AA4499", lw=2.0)
    tan_at(ax, xi, f, fp, half=0.20, label="$f'(\\xi)=m$")

    dot(ax, 0, 0); dot(ax, c, m, C_CHORD); dot(ax, 1, 0)
    dot(ax, xi1, f(xi1), C_CHORD, ms=7); dot(ax, xi2, f(xi2), "#AA4499", ms=7)
    dot(ax, xi, f(xi), C_TAN, ms=7)
    tag(ax, c, m, "$c$: $m=f(c)<0$", color=C_CHORD, dx=-58, dy=-12)
    tag(ax, xi1, f(xi1), "$\\xi_1$", color=C_CHORD, dx=-22, dy=-8, fs=10)
    tag(ax, xi2, f(xi2), "$\\xi_2$", color="#AA4499", dx=4, dy=4, fs=10)
    tag(ax, xi, f(xi), "$\\xi$", color=C_TAN, dx=-18, dy=-18, fs=10)

    ax.set_xlim(-0.04, 1.06)
    ax.set_ylim(-0.36, 0.16)
    bare(ax, ylabel="$y$",
         title="例 1：两条弦的斜率夹住 $m$，故某点切线斜率 $=m$")
    legend(ax, loc="upper left", fs=8.4)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex1-min.png"); plt.close(fig)


# ────────────────────────────── 例 2 ──────────────────────────────
def fig_ex1():
    f = lambda x: x * (2 - x)
    fp = lambda x: 2 - 2 * x
    x0, M = 1.0, 1.0

    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    x = np.linspace(0, 2, 400)
    ax.plot(x, f(x), color=C_CURVE, lw=2.4, zorder=5, label="$f(x)=x(2-x)$")

    seg(ax, 0, 0, x0, f(x0), label="弦 $O\\to(x_0,f(x_0))$: 斜率 $=M/x_0$")
    seg(ax, x0, f(x0), 2, 0, label="弦 $(x_0,f(x_0))\\to P$: 斜率 $=M/(2-x_0)$")

    tan_at(ax, 0.5, f, fp, half=0.35, label="切线斜率 $=f'(\\xi_1)=1$")
    tan_at(ax, 1.5, f, fp, half=0.35, color="#CC79A7",
           label="切线斜率 $=f'(\\xi_2)=-1$")

    dot(ax, 0, 0); dot(ax, 2, 0); dot(ax, x0, M, C_CHORD)
    dot(ax, 0.5, f(0.5), C_TAN, ms=7); dot(ax, 1.5, f(1.5), "#CC79A7", ms=7)
    tag(ax, x0, M, "$x_0$: $|f(x_0)|=M$", color=C_CHORD, dx=-52, dy=6)
    tag(ax, 0.5, f(0.5), "$\\xi_1$", color=C_TAN, dx=-4, dy=-22)
    tag(ax, 1.5, f(1.5), "$\\xi_2$", color="#CC79A7", dx=-4, dy=-22)
    tag(ax, 1.0, 1.0, "")
    ax.axhline(M, color=C_AUX, ls=":", lw=1.0, zorder=1)

    ax.set_xlim(-0.15, 2.2)
    ax.set_ylim(-0.15, 1.45)
    bare(ax, ylabel="$f(x)$", title="例 2 的两条弦：端点是 $x_0$ 与区间端点")
    legend(ax, loc="lower center", fs=8.6)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex2.png"); plt.close(fig)


# ────────────────────────────── 例 3 ──────────────────────────────
def fig_ex2():
    phi = lambda x: -(x - 2.2) ** 2 + 0.96
    phip = lambda x: -2 * (x - 2.2)
    c1, c2, eta = 1.5, 2.4, 2.5651

    fig, ax = plt.subplots(figsize=(6.6, 4.2))
    x = np.linspace(1, 3, 400)
    ax.plot(x, phi(x), color=C_CURVE, lw=2.4, zorder=5,
            label="$\\varphi(x)$")

    # 两条弦：1→2（斜率为正），2→eta（斜率为负）
    seg(ax, 1, phi(1), 2, phi(2), label="弦 $[1,2]$: 斜率 $>0$")
    seg(ax, 2, phi(2), eta, phi(eta), label="弦 $[2,\\eta]$: 斜率 $<0$")

    tan_at(ax, c1, phi, phip, half=0.3, label="$\\varphi'(c_1)>0$")
    tan_at(ax, c2, phi, phip, half=0.3, color="#CC79A7", label="$\\varphi'(c_2)<0$")

    dot(ax, 1, phi(1)); dot(ax, 2, phi(2)); dot(ax, eta, phi(eta))
    dot(ax, c1, phi(c1), C_TAN, ms=7); dot(ax, c2, phi(c2), "#CC79A7", ms=7)
    tag(ax, 1, phi(1), "$1$", dx=-14, dy=-14)
    tag(ax, 2, phi(2), "$2$", dx=2, dy=6)
    tag(ax, eta, phi(eta), "$\\eta$", dx=2, dy=-18)
    tag(ax, c1, phi(c1), "$c_1$", color=C_TAN, dx=-6, dy=-20)
    tag(ax, c2, phi(c2), "$c_2$", color="#CC79A7", dx=2, dy=6)

    ax.axhline(phi(eta), color=C_AUX, ls=":", lw=1.0, zorder=1)
    ax.annotate("$\\varphi(2)>\\varphi(\\eta)=\\int_2^3\\varphi$",
                xy=(2.9, phi(eta)), xytext=(1.05, 0.72), fontsize=9.5,
                fontfamily=CJK, color=C_PT)
    ax.set_xlim(0.9, 3.15)
    ax.set_ylim(-0.75, 1.35)
    bare(ax, ylabel="$\\varphi(x)$",
         title="例 3：两条弦斜率反号，再对 $\\varphi'$ 用一次定理")
    legend(ax, loc="lower right", fs=8.6)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex3.png"); plt.close(fig)


# ─────────────── 例 3（二阶导）：把 φ'' 看成 φ' 的弦的斜率 ───────────────
def fig_ex2_second():
    phi_p = lambda t: -3 * t ** 2 + 8 * t - 3      # φ(x) = -x^3 + 4x^2 - 3x
    phi_pp = lambda t: -6 * t + 8
    c1, c2, xi = 5 / 3, 2.33, 2.0

    fig, ax = plt.subplots(figsize=(6.6, 4.2))
    x = np.linspace(1, 3, 400)
    ax.plot(x, phi_p(x), color=C_CURVE, lw=2.4, zorder=5,
            label="$\\varphi'(x)$")
    ax.axhline(0, color=C_AUX, ls=":", lw=1.0, zorder=1)

    seg(ax, c1, phi_p(c1), c2, phi_p(c2), color=C_CHORD, z=7,
        label="弦 $(c_1,c_2)$: 斜率 $=\\varphi''(\\xi)<0$")
    tan_at(ax, xi, phi_p, phi_pp, half=0.36, label="$\\varphi''(\\xi)$")

    dot(ax, c1, phi_p(c1), C_CHORD); dot(ax, c2, phi_p(c2), C_CHORD)
    dot(ax, xi, phi_p(xi), C_TAN, ms=7)
    tag(ax, c1, phi_p(c1), "$\\varphi'(c_1)>0$", color=C_CHORD, dx=-30, dy=8, fs=10)
    tag(ax, c2, phi_p(c2), "$\\varphi'(c_2)<0$", color=C_CHORD, dx=6, dy=-6, fs=10)
    tag(ax, xi, phi_p(xi), "$\\xi$", color=C_TAN, dx=-14, dy=-8, fs=10.5)

    ax.set_xlim(0.92, 3.05)
    ax.set_ylim(-6.8, 3.4)
    bare(ax, ylabel="$\\varphi'$",
         title="例 3：$\\varphi''$ 是 $\\varphi'$ 这条曲线的弦的斜率")
    legend(ax, loc="lower left", fs=8.6)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex3-2nd.png"); plt.close(fig)



# ────────────────────────────── 例 4 ──────────────────────────────
def fig_ex3():
    f = lambda x: 1.5 * x - 0.5 * x ** 2
    fp = lambda x: 1.5 - x
    g = lambda x: f(x) - x
    x0, xi = 0.5, 0.25

    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    x = np.linspace(0, 1, 300)
    ax.plot(x, f(x), color=C_CURVE, lw=2.4, zorder=5,
            label="$f(x)=1.5x-0.5x^2$")
    ax.plot(x, g(x), color="#BBBBBB", lw=1.6, ls="-.", zorder=4,
            label="$g(x)=f(x)-$弦")

    seg(ax, 0, f(0), 1, f(1), label="弦 $AB$: 斜率 $=1$")
    tan_at(ax, xi, f, fp, half=0.22, label="$f'(\\xi)=1.25>1$")

    dot(ax, 0, 0); dot(ax, 1, 1)
    dot(ax, x0, f(x0), "#CC79A7")
    tag(ax, x0, f(x0), "$x_0$: $g(x_0)>0$", color="#CC79A7", dx=-24, dy=8)
    tag(ax, xi, f(xi), "$\\xi$", color=C_TAN, dx=-14, dy=-20)
    tag(ax, 0.05, 0.62, "$g$ 的最大值点在内部", color="#888888", dx=0, dy=0, fs=9.5)

    ax.set_xlim(-0.08, 1.15)
    ax.set_ylim(-0.08, 1.25)
    bare(ax, ylabel="$y$", title="例 4：弦抬高后 $g$ 有内部最大值，切线必比弦陡")
    legend(ax, loc="lower center", fs=8.6)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex4.png"); plt.close(fig)


# ────────────────────────────── 例 5 ──────────────────────────────
def fig_ex4():
    f = lambda x: x ** 3
    fp = lambda x: 3 * x ** 2
    xi = 1 / np.sqrt(3)

    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    x = np.linspace(0, 1, 300)
    ax.plot(x, f(x), color=C_CURVE, lw=2.4, zorder=5, label="$f(x)=x^3$")

    xs = np.linspace(-0.1, 1.12, 30)
    ax.plot(xs, 1.0 * xs, color=C_CHORD, ls="--", lw=1.8, zorder=4,
            label="弦 $AB$: 斜率 $=1$")
    tan_at(ax, xi, f, fp, half=0.24, label="$f'(\\xi)=1$")
    tan_at(ax, 0.8, f, fp, half=0.14, color="#CC79A7",
           label="$f'(0.8)=1.92>1$")

    dot(ax, 0, 0); dot(ax, 1, 1)
    dot(ax, xi, f(xi), C_TAN, ms=7); dot(ax, 0.8, f(0.8), "#CC79A7", ms=7)
    tag(ax, xi, f(xi), "$\\xi$", color=C_TAN, dx=-16, dy=-20)
    tag(ax, 0.8, f(0.8), "$0.8$", color="#CC79A7", dx=4, dy=-16)

    ax.set_xlim(-0.1, 1.12)
    ax.set_ylim(-0.06, 1.25)
    bare(ax, ylabel="$f(x)$", title="例 5：$|f'|$ 超过弦的斜率")
    legend(ax, loc="upper left", fs=8.6)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex5.png"); plt.close(fig)


# ────────────────────────────── 例 6 ──────────────────────────────
def fig_ex5():
    G = lambda x: x ** 2 - x
    Gp = lambda x: 2 * x - 1
    c = (np.sqrt(5) - 1) / 2          # G'(c) + G(c)/(b-a) = 0, a=0, b=1

    fig, ax = plt.subplots(figsize=(6.6, 4.2))
    x = np.linspace(-0.1, 1.9, 400)
    ax.plot(x, G(x), color=C_CURVE, lw=2.4, zorder=5, label="$G(x)=x^2-x$")

    # 过 (c,G(c)) 的切线，向右延伸 b-a = 1，恰好落到 x 轴
    xs = np.linspace(c, c + 1.0, 50)
    ax.plot(xs, Gp(c) * (xs - c) + G(c), color=C_TAN, lw=2.3, zorder=9,
            label="$G'(c)=-G(c)/(b-a)$")
    ax.plot([c + 1.0], [0.0], "o", color=C_TAN, ms=8, mec="white", mew=1.2,
            zorder=12)

    tan_at(ax, 0.5, G, Gp, half=0.28, color="#CC79A7", label="$\\xi$: $G'(\\xi)=0$")

    dot(ax, 0, 0); dot(ax, c, G(c))
    tag(ax, 0, 0, "$a$", dx=-16, dy=-16)
    tag(ax, c, G(c), "$c$", dx=-14, dy=-18)
    tag(ax, c + 1.0, 0.0, "走 $b-a$ 后回到 $0$", color=C_TAN, dx=-16, dy=-26)
    tag(ax, 0.5, G(0.5), "$\\xi$", color="#CC79A7", dx=-16, dy=-6)

    ax.axhline(0, color=C_AUX, ls=":", lw=1.0, zorder=1)
    ax.set_xlim(-0.15, 1.95)
    ax.set_ylim(-0.42, 1.75)
    bare(ax, ylabel="$G(x)$",
         title="例 6：$G'(c)$ 是这条斜线 —— 水平走 $b-a$ 正好落回 $x$ 轴")
    legend(ax, loc="upper left", fs=8.6)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-G.png"); plt.close(fig)


# ────────────────────────────── 例 7 ──────────────────────────────
def fig_ex6():
    f = lambda x: 2 * x * (1 - x)
    fp = lambda x: 2 - 4 * x
    c = 0.5

    fig, ax = plt.subplots(figsize=(6.6, 4.2))
    x = np.linspace(0, 1, 400)
    ax.plot(x, f(x), color=C_CURVE, lw=2.4, zorder=5, label="$f(x)=2x(1-x)$")

    xs = np.linspace(0, c, 200)
    ax.fill_between(xs, 0, f(xs), color=C_FILL, alpha=0.35, zorder=2,
                    label="$\\int_0^c f$")
    xs2 = np.linspace(c, 1, 200)
    ax.fill_between(xs2, 0, f(c), color="#F0E442", alpha=0.45, zorder=1,
                    label="$f(c)\\,(1-c)$")

    ax.axhline(f(c), color=C_AUX, ls=":", lw=1.1, zorder=1)
    tan_at(ax, c, f, fp, half=0.16, label="$f'(c)=0$")

    # 辅助函数 K(x)=xf'(x)+f(x)-∫_0^x f，K'(x)=xf''+2f'-f
    K = lambda t: 4 * t - 7 * t ** 2 + (2 / 3) * t ** 3
    ax.plot(x, K(x), color="#882255", lw=1.9, ls="-.", zorder=6,
            label="$K(x)=xf'+f-\\int_0^x f$")
    seg(ax, 0, 0, c, K(c), color=C_CHORD, z=7,
        label="弦 $OK$: 斜率 $=\\frac{K(c)-K(0)}{c}>0$")

    xi = 0.2437
    ax.plot(xi, K(xi), "o", color=C_CHORD, ms=7, mec="white", mew=1.2, zorder=12)
    tag(ax, xi, K(xi), "$\\xi$: $K'(\\xi)>0$", color=C_CHORD, dx=8, dy=-2, fs=10)

    dot(ax, 0, 0); dot(ax, c, f(c), C_CHORD)
    tag(ax, c, f(c), "$c$: $f'(c)=0$", color=C_CHORD, dx=6, dy=6)
    tag(ax, 0.62, 0.19, "$K(c)\\geq f(c)(1-c)>0$", color="#AA7700", dx=0, dy=0, fs=9.5)

    ax.set_xlim(-0.05, 1.05)
    ax.set_ylim(-0.03, 0.68)
    bare(ax, ylabel="$y$",
         title="例 7：内部最大值点使 $K(c)>K(0)$，弦斜率为正")
    legend(ax, loc="upper right", fs=8.4)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-K.png"); plt.close(fig)


# ───────── 例 4（弦的斜率视角）：偏离弦的点连出更陡的弦 ─────────
def fig_ex4_chord():
    a, b = 0.0, 1.0
    f = lambda x: x + 0.35 * np.sin(2 * np.pi * x)
    c1, c2 = 0.25, 0.75

    fig, ax = plt.subplots(figsize=(6.6, 4.2))
    x = np.linspace(a, b, 400)
    ax.plot(x, f(x), color=C_CURVE, lw=2.4, zorder=5, label="$y=f(x)$")

    xs = np.linspace(a - 0.05, b + 0.05, 30)
    ax.plot(xs, xs, color=C_CHORD, ls="--", lw=1.8, zorder=4,
            label="弦 $AB$: 斜率 $k=\\frac{f(b)-f(a)}{b-a}$")

    seg(ax, a, f(a), c1, f(c1), color="#009E73", ls="-", lw=2.0, z=7,
        label="弦 $AC$: 比 $AB$ 陡")
    seg(ax, c2, f(c2), b, f(b), color="#CC79A7", ls="-", lw=2.0, z=7,
        label="弦 $CB$: 比 $AB$ 陡")

    dot(ax, a, f(a)); dot(ax, b, f(b))
    dot(ax, c1, f(c1), "#009E73"); dot(ax, c2, f(c2), "#CC79A7")
    tag(ax, a, f(a), "$A$", dx=-14, dy=-16)
    tag(ax, b, f(b), "$B$", dx=8, dy=-14)
    tag(ax, c1, f(c1), "$C$: 曲线在弦上方", color="#009E73", dx=-10, dy=10, fs=9.5)
    tag(ax, c2, f(c2), "$D$: 曲线在弦下方", color="#CC79A7", dx=6, dy=-16, fs=9.5)

    ax.set_xlim(a - 0.06, b + 0.06)
    ax.set_ylim(-0.05, 1.08)
    bare(ax, ylabel="$y$", title="例 4：偏离弦的点连出更陡的弦")
    legend(ax, loc="upper left", fs=8.6)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex4-chord.png"); plt.close(fig)


# ───────── 例 4 情形一：g(c)>0，弦 AC 更陡 ─────────
def fig_ex4_case1():
    A, B, C = (0.0, 0.0), (1.0, 1.0), (0.5, 0.68)

    fig, ax = plt.subplots(figsize=(4.6, 3.4))
    xs = np.linspace(-0.05, 1.10, 30)
    ax.plot(xs, xs, color=C_CHORD, ls="--", lw=1.7, zorder=4,
            label="弦 $AB$: 斜率 $k$")
    seg(ax, A[0], A[1], C[0], C[1], color="#009E73", ls="-", lw=2.4, z=7,
        label="弦 $AC$: 斜率 $>k$")

    dot(ax, *A); dot(ax, *B); dot(ax, *C, "#009E73")
    tag(ax, *A, "$A$", dx=-16, dy=-14)
    tag(ax, *B, "$B$", dx=6, dy=-14)
    tag(ax, *C, "$C$: $g(c)>0$", color="#009E73", dx=-16, dy=8, fs=9.5)
    ax.annotate("$=f'(\\xi)$", xy=(0.3, 0.408), xytext=(-52, -2),
                textcoords="offset points", color="#009E73", fontsize=9.5,
                fontweight="bold", fontfamily=CJK, zorder=14)

    ax.set_xlim(-0.06, 1.10)
    ax.set_ylim(-0.05, 1.12)
    bare(ax, ylabel="$y$", title="情形一：弦 $AC$ 比 $AB$ 陡")
    legend(ax, loc="lower right", fs=8.4)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex4-case1.png"); plt.close(fig)


# ───────── 例 4 情形二：g(c)<0，弦 CB 更陡 ─────────
def fig_ex4_case2():
    A, B, C = (0.0, 0.0), (1.0, 1.0), (0.6, 0.42)

    fig, ax = plt.subplots(figsize=(4.6, 3.4))
    xs = np.linspace(-0.05, 1.10, 30)
    ax.plot(xs, xs, color=C_CHORD, ls="--", lw=1.7, zorder=4,
            label="弦 $AB$: 斜率 $k$")
    seg(ax, C[0], C[1], B[0], B[1], color="#CC79A7", ls="-", lw=2.4, z=7,
        label="弦 $CB$: 斜率 $>k$")

    dot(ax, *A); dot(ax, *B); dot(ax, *C, "#CC79A7")
    tag(ax, *A, "$A$", dx=-16, dy=-14)
    tag(ax, *B, "$B$", dx=6, dy=-14)
    tag(ax, *C, "$C$: $g(c)<0$", color="#CC79A7", dx=-56, dy=-14, fs=9.5)
    ax.annotate("$=f'(\\xi)$", xy=(0.8, 0.71), xytext=(8, 6),
                textcoords="offset points", color="#CC79A7", fontsize=9.5,
                fontweight="bold", fontfamily=CJK, zorder=14)

    ax.set_xlim(-0.06, 1.10)
    ax.set_ylim(-0.05, 1.12)
    bare(ax, ylabel="$y$", title="情形二：弦 $CB$ 比 $AB$ 陡")
    legend(ax, loc="upper left", fs=8.4)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex4-case2.png"); plt.close(fig)


# ───────── 例 4(2) 情形一：弦不水平，切线更陡 ─────────
def fig_ex4b_case1():
    A, B, C = (0.0, 0.0), (1.0, 1.0), (0.5, 0.68)

    fig, ax = plt.subplots(figsize=(4.6, 3.4))
    xs = np.linspace(-0.05, 1.10, 30)
    ax.plot(xs, xs, color=C_CHORD, ls="--", lw=1.7, zorder=4,
            label="弦 $AB$: 斜率 $k\\neq0$")
    seg(ax, A[0], A[1], C[0], C[1], color="#009E73", ls="-", lw=2.4, z=7,
        label="弦 $AC$: 更陡")

    dot(ax, *A); dot(ax, *B); dot(ax, *C, "#009E73")
    tag(ax, *A, "$A$", dx=-16, dy=-14)
    tag(ax, *B, "$B$", dx=6, dy=-14)
    tag(ax, *C, "$|f'(\\xi)|>|k|$", color="#009E73", dx=-30, dy=8, fs=9.5)

    ax.set_xlim(-0.06, 1.10)
    ax.set_ylim(-0.05, 1.12)
    bare(ax, ylabel="$y$", title="情形一：弦不水平")
    legend(ax, loc="lower right", fs=8.4)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex4b-case1.png"); plt.close(fig)


# ───────── 例 4(2) 情形一·子情形二：f(b)<f(a)，弦下斜 ─────────
def fig_ex4b_case1b():
    A, B, C = (0.0, 1.0), (1.0, 0.0), (0.5, 0.68)

    fig, ax = plt.subplots(figsize=(4.6, 3.4))
    xs = np.linspace(-0.05, 1.10, 30)
    ax.plot(xs, 1 - xs, color=C_CHORD, ls="--", lw=1.7, zorder=4,
            label="弦 $AB$: 斜率 $k<0$")
    seg(ax, C[0], C[1], B[0], B[1], color="#D55E00", ls="-", lw=2.4, z=7,
        label="弦 $CB$: 更陡")

    dot(ax, *A); dot(ax, *B); dot(ax, *C, "#D55E00")
    tag(ax, *A, "$A$", dx=-16, dy=8)
    tag(ax, *B, "$B$", dx=6, dy=-14)
    tag(ax, *C, "$C$", color="#D55E00", dx=-6, dy=8, fs=9.5)
    ax.annotate("$|f'(\\xi)|>|k|$", xy=(0.75, 0.34), xytext=(-30, -14),
                textcoords="offset points", color="#D55E00", fontsize=9.5,
                fontweight="bold", fontfamily=CJK, zorder=14)

    ax.set_xlim(-0.06, 1.10)
    ax.set_ylim(-0.05, 1.12)
    bare(ax, ylabel="$y$", title="子情形二：$f(b)<f(a)$")
    legend(ax, loc="upper right", fs=8.4)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex4b-case1b.png"); plt.close(fig)


# ───────── 例 4(2) 情形二：弦水平，存在非零斜率的弦 ─────────
def fig_ex4b_case2():
    A, B, C = (0.0, 0.5), (1.0, 0.5), (0.62, 0.82)

    fig, ax = plt.subplots(figsize=(4.6, 3.4))
    ax.plot([-0.05, 1.10], [0.5, 0.5], color=C_CHORD, ls="--", lw=1.7, zorder=4,
            label="弦 $AB$: 斜率 $0$")
    seg(ax, A[0], A[1], C[0], C[1], color="#CC79A7", ls="-", lw=2.4, z=7,
        label="弦 $AC$: 斜率 $\\neq0$")

    dot(ax, *A); dot(ax, *B); dot(ax, *C, "#CC79A7")
    tag(ax, *A, "$A$", dx=-16, dy=-14)
    tag(ax, *B, "$B$", dx=6, dy=-14)
    tag(ax, *C, "$C$: $f(x_0)\\neq f(a)$", color="#CC79A7", dx=-8, dy=8, fs=9.5)
    ax.annotate("$|f'(\\xi)|>0$", xy=(0.31, 0.66), xytext=(-46, -2),
                textcoords="offset points", color="#CC79A7", fontsize=9.5,
                fontweight="bold", fontfamily=CJK, zorder=14)

    ax.set_xlim(-0.06, 1.10)
    ax.set_ylim(0.34, 0.96)
    bare(ax, ylabel="$y$", title="情形二：弦水平")
    legend(ax, loc="lower right", fs=8.4)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex4b-case2.png"); plt.close(fig)


# ───────── 例 2(2)：两条固定弦交于 (1,M)，函数图像在其下方 ─────────
def fig_ex2_case2():
    M = 1.0
    A, B, P = (0.0, 0.0), (2.0, 0.0), (1.0, M)

    fig, ax = plt.subplots(figsize=(5.6, 3.6))

    xs = np.linspace(-0.12, 2.12, 30)
    ax.plot(xs, M * xs, color=C_CHORD, ls="--", lw=2.0, zorder=6,
            label="弦 $L_1$: 过 $(0,0)$, 斜率 $M$")
    ax.plot(xs, -M * (xs - 2), color="#CC79A7", ls="--", lw=2.0, zorder=6,
            label="弦 $L_2$: 过 $(2,0)$, 斜率 $-M$")

    xf = np.linspace(0, 2, 300)
    ax.plot(xf, 0.5 * xf * (2 - xf), color=C_CURVE, lw=2.4, zorder=5,
            label="函数图像在两弦下方")

    dot(ax, *A); dot(ax, *B); dot(ax, *P, C_PT)
    tag(ax, *A, "$A$", dx=-16, dy=-14)
    tag(ax, *B, "$B$", dx=6, dy=-14)
    tag(ax, *P, "交点 $(1,M)$: 最值点", dx=-38, dy=10, fs=9.5)

    ax.set_xlim(-0.15, 2.15)
    ax.set_ylim(-0.12, 1.32)
    bare(ax, ylabel="$y$", title="两条固定弦交于 $(1,M)$，函数在其下方")
    legend(ax, loc="lower center", fs=8.0)
    fig.tight_layout(); fig.savefig(SAVE + "fig-lg-ex2b.png"); plt.close(fig)


if __name__ == "__main__":
    for fn in (fig_idea, fig_ex_min, fig_ex1, fig_ex2_second, fig_ex2, fig_ex3, fig_ex4, fig_ex5, fig_ex6):
        fn()
        print("ok:", fn.__name__)
