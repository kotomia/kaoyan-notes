"""二重积分平面图 — matplotlib 重绘（无网格 / 去脊线 / CJK / Okabe-Ito）."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

# ═══════════ palette ═══════════
CURVE = "#0072B2"
CHORD = "#D55E00"
TAN   = "#009E73"
PT    = "#333333"
AUX   = "#999999"
FILL  = "#56B4E9"
VIO   = "#882255"
PUR   = "#AA4499"

# ═══════════ CJK ═══════════
CJK_FONT = "Microsoft YaHei"
_avail = [f.name for f in fm.fontManager.ttflist]
if CJK_FONT not in _avail:
    CJK_FONT = "SimHei"
if CJK_FONT not in _avail:
    CJK_FONT = "DejaVu Sans"

plt.rcParams.update({
    "font.sans-serif": [CJK_FONT, "DejaVu Sans"],
    "font.family": "sans-serif",
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.fonttype": "none",
    "path.simplify_threshold": 0,
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.06,
})

SAVE = "<VAULT>/笔记/math/高等数学/第11章：二重积分/assets/"


def bare(ax, xlabel=None, ylabel=None, title=None, ticks=True, fs=10.5, tfs=11.5):
    """去脊线 + 无网格 + CJK 刻度."""
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#888888")
        ax.spines[s].set_linewidth(1.1)
    ax.grid(False)
    if not ticks:
        ax.set_xticks([]); ax.set_yticks([])
    ax.tick_params(colors="#666666", labelsize=9.5)
    for lb in ax.get_xticklabels() + ax.get_yticklabels():
        lb.set_fontfamily(CJK_FONT)
    if xlabel is not None:
        ax.set_xlabel(xlabel, fontsize=fs)
    if ylabel is not None:
        ax.set_ylabel(ylabel, fontsize=fs)
    if title is not None:
        ax.set_title(title, fontsize=tfs, fontweight="bold", pad=9,
                     fontfamily=CJK_FONT)
    ax.set_aspect("equal", adjustable="box")


def arr(ax, p0, p1, color=PT, lw=1.6, ls="-", z=8, both=False):
    """箭头 p0 -> p1."""
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="<|-|>" if both else "-|>",
                                color=color, lw=lw, ls=ls,
                                shrinkA=0, shrinkB=0,
                                mutation_scale=13),
                zorder=z)


def tag(ax, x, y, s, color=PT, dx=0, dy=0, fs=10.5, ha="center", va="center",
        box=False, z=12):
    ax.annotate(s, xy=(x, y), xytext=(dx, dy), textcoords="offset points",
                fontsize=fs, color=color, fontweight="bold",
                fontfamily=CJK_FONT, ha=ha, va=va, zorder=z,
                bbox=dict(boxstyle="round,pad=0.28", fc="white",
                          ec=color, alpha=0.9) if box else None)


def dot(ax, x, y, color=PT, ms=7.5, z=11):
    ax.plot(x, y, "o", color=color, ms=ms, mec="white", mew=1.1, zorder=z)


def arc(ax, r, a1, a2, color=AUX, lw=1.2, ls="--", z=6):
    t = np.linspace(a1, a2, 120)
    ax.plot(r * np.cos(t), r * np.sin(t), color=color, lw=lw, ls=ls, zorder=z)


# ═══════════════════════════════════════════════════════════
# 1. X 型 / Y 型
# ═══════════════════════════════════════════════════════════
def fig_xy_type():
    x = np.linspace(0, 1, 400)
    lo, up = x ** 2, np.sqrt(x)
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.7))
    fig.subplots_adjust(wspace=0.28)

    for ax, kind in zip(axes, ("x", "y")):
        ax.fill_between(x, lo, up, color=FILL, alpha=0.28, lw=0, zorder=1)
        ax.plot(x, lo, color=CURVE, lw=2.2, zorder=5)
        ax.plot(x, up, color=PUR, lw=2.2, zorder=5)
        for v in (0.0, 1.0):
            if kind == "x":
                ax.axvline(v, color=AUX, lw=0.9, ls="--", alpha=0.6, zorder=3)
            else:
                ax.axhline(v, color=AUX, lw=0.9, ls="--", alpha=0.6, zorder=3)

    ax = axes[0]
    x0 = 0.36
    arr(ax, (x0, x0 ** 2), (x0, np.sqrt(x0)), CHORD, lw=2.0)
    tag(ax, 0.68, 0.18, "先遇下界，后遇上界", CHORD, dx=0, dy=0, fs=9.5, box=True)
    tag(ax, 0.80, 0.90, r"$y=\varphi_2(x)$", VIO, dx=0, dy=0, fs=10)
    tag(ax, 0.86, 0.40, r"$y=\varphi_1(x)$", CURVE, dx=0, dy=0, fs=10)
    tag(ax, 1.0, 0, r"$b$", PT, dx=18, dy=-14, fs=11)
    tag(ax, 0.0, 0, r"$a$", PT, dx=-18, dy=-14, fs=11)
    bare(ax, r"$x$", r"$y$", "X 型（先对 $y$ 积分）", ticks=False)

    ax = axes[1]
    y0 = 0.36
    arr(ax, (y0 ** 2, y0), (np.sqrt(y0), y0), CHORD, lw=2.0)
    tag(ax, 0.45, 0.24, "先遇左界，后遇右界", CHORD, dx=0, dy=0, fs=9.5, box=True)
    tag(ax, 0.0625, 0.25, r"$x=\psi_1(y)$", CURVE, dx=14, dy=-22, fs=10)
    tag(ax, 0.5477, 0.30, r"$x=\psi_2(y)$", PUR, dx=54, dy=-18, fs=10)
    tag(ax, 0.0, 1.0, r"$d$", PT, dx=-18, dy=10, fs=11)
    tag(ax, 0.0, 0.0, r"$c$", PT, dx=-18, dy=-14, fs=11)
    bare(ax, r"$x$", r"$y$", "Y 型（先对 $x$ 积分）", ticks=False)

    fig.savefig(SAVE + "di-xy-type.png")
    plt.close(fig)
    print("di-xy-type.png")


# ═══════════════════════════════════════════════════════════
# 2. 交换积分次序
# ═══════════════════════════════════════════════════════════
def fig_swap_order():
    fig, ax = plt.subplots(figsize=(5.8, 4.3))
    x = np.linspace(np.pi / 2, np.pi, 400)
    s = np.sin(x)

    ax.fill_between(x, s, 1.0, color=FILL, alpha=0.28, lw=0, zorder=1)
    ax.plot(x, s, color=CURVE, lw=2.4, zorder=5)
    ax.plot([np.pi / 2 - 0.05, np.pi + 0.05], [1, 1], color=PT, lw=1.8, zorder=5)
    for xv in (np.pi / 2, np.pi):
        ax.axvline(xv, color=AUX, lw=0.9, ls="--", alpha=0.65, zorder=3)

    y0 = 0.5
    xa = np.pi - np.arcsin(y0)
    arr(ax, (xa, y0), (np.pi, y0), CHORD, lw=2.0)
    tag(ax, 0.5 * (xa + np.pi), y0 + 0.075,
        r"$x$：$\pi-\arcsin y \rightarrow \pi$", CHORD, fs=10, box=True)
    tag(ax, 2.32, 0.62, r"$y=\sin x$", CURVE, dx=0, dy=0, fs=10.5)
    tag(ax, np.pi - 0.28, 1.0, r"$y=1$", PT, dx=0, dy=-14, fs=10.5)
    tag(ax, xa, 0.0, r"$\pi-\arcsin y$", CHORD, dx=0, dy=-16, fs=9.5)

    ax.set_xticks([np.pi / 2, xa, np.pi])
    ax.set_xticklabels([r"$\frac{\pi}{2}$", r"$\frac{5\pi}{6}$", r"$\pi$"])
    ax.set_yticks([0, 0.5, 1])
    ax.set_xlim(np.pi / 2 - 0.12, np.pi + 0.12)
    ax.set_ylim(-0.09, 1.12)
    bare(ax, r"$x$", r"$y$",
         r"$D:\ \frac{\pi}{2}\leq x\leq\pi,\ \sin x\leq y\leq 1$")
    ax.set_aspect("auto")
    fig.savefig(SAVE + "di-swap-order.png")
    plt.close(fig)
    print("di-swap-order.png")


# ═══════════════════════════════════════════════════════════
# 3. arcsin 区域（三角形）
# ═══════════════════════════════════════════════════════════
def fig_arcsin():
    fig, ax = plt.subplots(figsize=(5.2, 4.3))
    ax.fill([0, 1, 1], [0, 1, 0], color=FILL, alpha=0.28, lw=0, zorder=1)
    ax.plot([0, 1], [0, 1], color=CURVE, lw=2.4, zorder=5)
    ax.plot([1, 1], [0, 1], color=PUR, lw=2.4, zorder=5)

    y0 = 0.55
    arr(ax, (y0, y0), (1.0, y0), CHORD, lw=2.0)
    tag(ax, 0.79, y0 + 0.07, r"$x$：从 $y$ 到 $1$", CHORD, fs=10, box=True)
    tag(ax, 0.72, 0.80, r"$y=x$", CURVE, dx=8, dy=6, fs=10.5)
    tag(ax, 1.0, 0.48, r"$x=1$", PUR, dx=22, dy=0, fs=10.5)
    tag(ax, 0.42, 0.075, r"$y=0$", PT, dx=0, dy=0, fs=10)

    ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
    ax.set_xlim(-0.08, 1.22); ax.set_ylim(-0.1, 1.12)
    bare(ax, r"$x$", r"$y$", r"$D:\ 0\leq y\leq 1,\ y\leq x\leq 1$")
    fig.savefig(SAVE + "di-arcsin.png")
    plt.close(fig)
    print("di-arcsin.png")


# ═══════════════════════════════════════════════════════════
# 4. 极坐标三情形
# ═══════════════════════════════════════════════════════════
def fig_polar_3cases():
    fig, axes = plt.subplots(1, 3, figsize=(10.4, 3.7))
    fig.subplots_adjust(wspace=0.22)
    th = np.linspace(0, 2 * np.pi, 400)

    # (a) 极点在外
    ax = axes[0]
    cx, cy, r0 = 1.80, 1.02, 0.62
    ax.fill(cx + r0 * np.cos(th), cy + r0 * np.sin(th),
            color=FILL, alpha=0.26, lw=0, zorder=1)
    ax.plot(cx + r0 * np.cos(th), cy + r0 * np.sin(th),
            color=CURVE, lw=2.2, zorder=5)
    d = np.hypot(cx, cy)
    base = np.arctan2(cy, cx)
    da = np.arcsin(r0 / d)
    L = d * np.cos(da) + 0.55
    for sgn in (+1, -1):
        a = base + sgn * da
        arr(ax, (0, 0), (L * np.cos(a), L * np.sin(a)), CHORD, lw=1.5)
    arr(ax, (0, 0), (d + r0 + 0.1, 0) if False else (np.cos(base) * (d + r0 + 0.12),
                                                     np.sin(base) * (d + r0 + 0.12)),
        AUX, lw=1.2, ls="--")
    arc(ax, 0.62, base - da, base + da, AUX, lw=1.2)
    tag(ax, 0.80 * np.cos(base - da) - 0.05, 0.80 * np.sin(base - da) + 0.06,
        r"$\alpha$", AUX, fs=10)
    tag(ax, 0.86 * np.cos(base + da) + 0.03, 0.86 * np.sin(base + da) + 0.10,
        r"$\beta$", AUX, fs=10)
    tag(ax, d * 0.62 * np.cos(base), d * 0.62 * np.sin(base) - 0.05,
        r"$r_1$", CHORD, dx=0, dy=-16, fs=10)
    tag(ax, (d + r0 * 0.55) * np.cos(base), (d + r0 * 0.55) * np.sin(base) + 0.06,
        r"$r_2$", CHORD, dx=0, dy=16, fs=10)
    tag(ax, cx - 0.30, cy - 0.42, r"$D$", CURVE, fs=12)
    dot(ax, 0, 0, PT, 7)
    tag(ax, 0, 0, r"$O$", PT, dx=-13, dy=-11, fs=11)
    tag(ax, 1.10, 2.05, r"$r_1(\theta)\leq r\leq r_2(\theta)$", PT, fs=10)
    bare(ax, None, None, "极点 $O$ 在 $D$ 外", ticks=False, tfs=11.5)

    # (b) 极点在边界上
    ax = axes[1]
    a1, a2, R = 0.32, 1.24, 1.45
    tt = np.linspace(a1, a2, 240)
    ax.fill(np.concatenate(([0], R * np.cos(tt), [0])),
            np.concatenate(([0], R * np.sin(tt), [0])),
            color=FILL, alpha=0.26, lw=0, zorder=1)
    ax.plot(R * np.cos(tt), R * np.sin(tt), color=CURVE, lw=2.2, zorder=5)
    for a in (a1, a2):
        arr(ax, (0, 0), (R * np.cos(a), R * np.sin(a)), CHORD, lw=1.5)
    arr(ax, (0, 0), (R * np.cos(0.78), R * np.sin(0.78)), AUX, lw=1.2, ls="--")
    arc(ax, 0.55, a1, a2, AUX, lw=1.2)
    tag(ax, 0.68 * np.cos(a1) + 0.02, 0.68 * np.sin(a1) + 0.06, r"$\alpha$", AUX, fs=10)
    tag(ax, 0.70 * np.cos(a2) + 0.02, 0.70 * np.sin(a2) + 0.08, r"$\beta$", AUX, fs=10)
    tag(ax, 0.62 * np.cos(0.78), 0.62 * np.sin(0.78) + 0.20, r"$r(\theta)$", CHORD,
        dx=0, dy=0, fs=10)
    tag(ax, 0.86 * np.cos(1.00) + 0.16, 0.86 * np.sin(1.00) - 0.06, r"$D$",
        CURVE, fs=12)
    dot(ax, 0, 0, PT, 7)
    tag(ax, 0, 0, r"$O$", PT, dx=-13, dy=-11, fs=11)
    tag(ax, 0.30, 1.72, r"$0\leq r\leq r(\theta)$", PT, fs=10)
    bare(ax, None, None, "极点 $O$ 在 $D$ 边界上", ticks=False, tfs=11.5)

    # (c) 极点在内部
    ax = axes[2]
    cx, cy, R = 0.14, 0.10, 1.34
    ax.fill(cx + R * np.cos(th), cy + R * np.sin(th),
            color=FILL, alpha=0.26, lw=0, zorder=1)
    ax.plot(cx + R * np.cos(th), cy + R * np.sin(th),
            color=CURVE, lw=2.2, zorder=5)
    arr(ax, (0, 0), (cx + R * np.cos(0.62), cy + R * np.sin(0.62)), AUX,
        lw=1.2, ls="--")
    arc(ax, 0.55, 0.0, 2 * np.pi, AUX, lw=1.1)
    tag(ax, (cx + R * np.cos(0.62)) * 0.62, (cy + R * np.sin(0.62)) * 0.62 + 0.20,
        r"$\rho(\theta)$", CHORD, dx=0, dy=0, fs=10)
    tag(ax, -0.72, -0.55, r"$D$", CURVE, fs=12)
    dot(ax, 0, 0, PT, 7)
    tag(ax, 0, 0, r"$O$", PT, dx=-13, dy=-11, fs=11)
    tag(ax, 0, 1.72, r"$0\leq r\leq\rho(\theta)$", PT, fs=10)
    bare(ax, None, None, "极点 $O$ 在 $D$ 内部", ticks=False, tfs=11.5)

    fig.savefig(SAVE + "di-polar-3cases.png")
    plt.close(fig)
    print("di-polar-3cases.png")


# ═══════════════════════════════════════════════════════════
# 5. 极坐标圆环（第一象限）
# ═══════════════════════════════════════════════════════════
def fig_polar_annulus():
    fig, ax = plt.subplots(figsize=(5.4, 4.6))
    r1, r2 = 0.5, 1.42
    tt = np.linspace(0, np.pi / 2, 240)

    X = np.concatenate([r2 * np.cos(tt), r1 * np.cos(tt)[::-1]])
    Y = np.concatenate([r2 * np.sin(tt), r1 * np.sin(tt)[::-1]])
    ax.fill(X, Y, color=FILL, alpha=0.26, lw=0, zorder=1)
    ax.plot(r2 * np.cos(tt), r2 * np.sin(tt), color=CURVE, lw=2.3, zorder=5)
    ax.plot(r1 * np.cos(tt), r1 * np.sin(tt), color=PUR, lw=2.3, zorder=5)
    ax.plot([0, r2], [0, 0], color=CURVE, lw=2.0, zorder=5)
    ax.plot([0, 0], [0, r2], color=CURVE, lw=2.0, zorder=5)

    a = np.pi / 4
    arr(ax, (r1 * np.cos(a), r1 * np.sin(a)),
        (r2 * np.cos(a), r2 * np.sin(a)), CHORD, lw=2.2)
    tag(ax, 0.60, 1.22, r"$\frac{1}{2}\leq r\leq x$", CHORD, fs=10, box=True)
    q = r2 / np.sqrt(2)
    ax.plot([0, q], [0, q], color=AUX, lw=1.1, ls="--", zorder=4)
    tag(ax, 1.06, 1.03, r"$u=v$", AUX, dx=26, dy=14, fs=10)
    arc(ax, 0.26, 0, np.pi / 2, AUX, lw=1.1)
    tag(ax, 0.60, 0.20, r"$0\leq\theta\leq\frac{\pi}{2}$", PT, fs=9.5, box=True)

    ax.set_xticks([0, 0.5, 1]); ax.set_yticks([0, 0.5, 1])
    ax.set_xlim(-0.05, 1.55); ax.set_ylim(-0.05, 1.68)
    bare(ax, r"$u$", r"$v$", r"$D(x):\ \frac{1}{4}\leq u^2+v^2\leq x^2$")
    fig.savefig(SAVE + "di-polar-annulus.png")
    plt.close(fig)
    print("di-polar-annulus.png")


# ═══════════════════════════════════════════════════════════
# 6. 雅可比
# ═══════════════════════════════════════════════════════════
def fig_jacobian():
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.9))
    fig.subplots_adjust(wspace=0.42)

    u0, u1, v0, v1 = 0.35, 0.95, 0.45, 0.85
    ax = axes[0]
    ax.fill([u0, u1, u1, u0], [v0, v0, v1, v1],
            color=FILL, alpha=0.30, lw=0, zorder=1)
    ax.plot([u0, u1, u1, u0, u0], [v0, v0, v1, v1, v0],
            color=CURVE, lw=2.3, zorder=5)
    tag(ax, 0.65, 0.65, r"$\mathrm{d}u\,\mathrm{d}v$", CURVE, fs=11, box=True)
    arr(ax, (u1 + 0.03, 0.65), (u1 + 0.20, 0.65), PT, lw=1.6)
    ax.set_xticks([u0, u1]); ax.set_yticks([v0, v1])
    ax.set_xlim(u0 - 0.12, u1 + 0.34)
    bare(ax, r"$u$", r"$v$", r"$(u,v)$ 平面")
    ax.set_aspect("equal", adjustable="box")

    ax = axes[1]
    cs = np.array([[u0, v0], [u1, v0], [u1, v1], [u0, v1]])
    xm = cs[:, 0] + 0.45 * cs[:, 1]
    ym = cs[:, 1] + 0.25 * cs[:, 0]
    ax.fill(xm, ym, color=FILL, alpha=0.30, lw=0, zorder=1)
    ax.plot(np.append(xm, xm[0]), np.append(ym, ym[0]),
            color=CHORD, lw=2.3, zorder=5)
    tag(ax, xm.mean(), ym.mean(), r"$|J|\,\mathrm{d}u\,\mathrm{d}v$", CHORD,
        fs=11, box=True)
    tag(ax, 0.62, 1.19, r"$x=x(u,v)$" + "\n" + r"$y=y(u,v)$", PT, fs=10,
        box=True)
    ax.set_xticks([0.6, 0.8, 1.0, 1.2]); ax.set_yticks([0.6, 0.8, 1.0])
    ax.set_xlim(0.42, 1.52)
    ax.set_ylim(0.42, 1.30)
    bare(ax, r"$x$", r"$y$", r"$(x,y)$ 平面")
    ax.set_aspect("equal", adjustable="box")

    fig.savefig(SAVE + "di-jacobian.png")
    plt.close(fig)
    print("di-jacobian.png")


# ═══════════════════════════════════════════════════════════
# 7. 1/4 单位圆
# ═══════════════════════════════════════════════════════════
def fig_quarter_circle():
    fig, ax = plt.subplots(figsize=(5.2, 4.5))
    tt = np.linspace(0, np.pi / 2, 240)
    ax.fill(np.concatenate(([0], np.cos(tt), [0])),
            np.concatenate(([0], np.sin(tt), [0])),
            color=FILL, alpha=0.28, lw=0, zorder=1)
    ax.plot(np.cos(tt), np.sin(tt), color=CURVE, lw=2.4, zorder=5)
    ax.plot([0, 0], [0, 1], color=CURVE, lw=2.0, zorder=5)
    ax.plot([0, 1], [0, 0], color=CURVE, lw=2.0, zorder=5)

    a = 0.86
    arr(ax, (0, 0), (0.97 * np.cos(a), 0.97 * np.sin(a)), CHORD, lw=2.0)
    tag(ax, 0.45 * np.cos(a), 0.45 * np.sin(a), r"$r$", CHORD,
        dx=-16, dy=8, fs=10.5)
    arc(ax, 0.26, 0, np.pi / 2, AUX, lw=1.1)
    tag(ax, 0.175, 0.315, r"$0\leq\theta\leq\frac{\pi}{2}$", PT, fs=9.5)
    tag(ax, 0.70, 0.52, r"$r\leq1$", CURVE, fs=10)
    tag(ax, 0, 0, r"$O$", PT, dx=-13, dy=-11, fs=11)
    dot(ax, 0, 0, PT, 7)

    ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
    ax.set_xlim(-0.08, 1.16); ax.set_ylim(-0.08, 1.16)
    bare(ax, r"$x$", r"$y$", r"$D:\ x^2+y^2\leq 1,\ x,y\geq 0$")
    fig.savefig(SAVE + "di-quarter-circle.png")
    plt.close(fig)
    print("di-quarter-circle.png")


# ═══════════════════════════════════════════════════════════
# 8. x+y 型换元三角形
# ═══════════════════════════════════════════════════════════
def fig_triangle_sub():
    fig, ax = plt.subplots(figsize=(5.2, 4.5))
    ax.fill([0, 1, 0], [0, 0, 1], color=FILL, alpha=0.28, lw=0, zorder=1)
    ax.plot([1, 0], [0, 1], color=CURVE, lw=2.4, zorder=5)
    ax.plot([0, 1], [0, 0], color=PUR, lw=2.0, zorder=5)
    ax.plot([0, 0], [0, 1], color=PUR, lw=2.0, zorder=5)

    arr(ax, (0.09, 0.51), (0.51, 0.09), CHORD, lw=2.0)
    tag(ax, 0.40, 0.46, r"$u=x+y$", CHORD, dx=-16, dy=14, fs=10.5)
    tag(ax, 0.62, 0.46, r"$u=1$", CURVE, dx=16, dy=6, fs=10.5)
    tag(ax, 0.32, 0.30, r"$0\leq v\leq u\leq 1$", PT, dx=22, dy=-16, fs=9.5)

    ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
    ax.set_xlim(-0.08, 1.16); ax.set_ylim(-0.08, 1.16)
    bare(ax, r"$x$", r"$y$", r"$D:\ x\geq0,\ y\geq0,\ x+y\leq1$")
    fig.savefig(SAVE + "di-triangle-sub.png")
    plt.close(fig)
    print("di-triangle-sub.png")


def rect_shape(ax, x, y, w, h, color=FILL, alpha=0.55, z=6):
    ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h,
                               fc=color, ec="white", lw=1.0,
                               alpha=alpha, zorder=z))


def ellipse(cx, cy, a, b, n=400):
    t = np.linspace(0, 2 * np.pi, n)
    return cx + a * np.cos(t), cy + b * np.sin(t)


# ═══════════════════════════════════════════════════════════
# 9. 对称性：偶倍奇零（关于 y 轴）
# ═══════════════════════════════════════════════════════════
def fig_sym_oddeven():
    fig, ax = plt.subplots(figsize=(5.6, 4.3))
    a, b, cy = 0.95, 0.74, 0.15
    X, Y = ellipse(0, cy, a, b)
    ax.fill(X, Y, color=FILL, alpha=0.22, lw=0, zorder=1)
    ax.plot(X, Y, color=CURVE, lw=2.2, zorder=5)
    ax.plot([0, 0], [cy - b - 0.3, cy + b + 0.3], color=AUX, lw=1.4,
            ls="--", zorder=4)

    x0, h = 0.55, 0.46
    rect_shape(ax, x0, cy, 0.15, h, FILL, 0.6)
    rect_shape(ax, -x0, cy, 0.15, h, FILL, 0.6)
    ax.plot([-x0, x0], [cy, cy], color=AUX, lw=1.0, ls=":", zorder=6)
    dot(ax, x0, cy + h / 2, TAN, 6.5)
    dot(ax, -x0, cy + h / 2, TAN, 6.5)
    tag(ax, x0, cy + h / 2 + 0.06, r"$f(x,y)\,\mathrm{d}\sigma$", TAN,
        dx=0, dy=12, fs=9)
    tag(ax, -x0, cy + h / 2 + 0.06, r"$f(-x,y)\,\mathrm{d}\sigma$", TAN,
        dx=0, dy=12, fs=9)
    tag(ax, x0, cy - h / 2 - 0.14, r"$x_0$", PT, fs=10)
    tag(ax, -x0, cy - h / 2 - 0.14, r"$-x_0$", PT, fs=10)
    tag(ax, 0, cy + b + 0.42, r"$y$ 轴：对称轴", AUX, fs=10)
    tag(ax, 0, 0, r"$O$", PT, dx=-12, dy=-11, fs=10.5)
    tag(ax, -0.32, 0.80, r"$D$", CURVE, fs=12)

    ax.set_xlim(-1.35, 1.35); ax.set_ylim(-0.85, 1.35)
    bare(ax, None, None, "偶倍奇零（$D$ 关于 $y$ 轴对称）", ticks=False)
    fig.savefig(SAVE + "di-sym-oddeven.png")
    plt.close(fig)
    print("di-sym-oddeven.png")


# ═══════════════════════════════════════════════════════════
# 10. 关于 x=a / y=a 对称
# ═══════════════════════════════════════════════════════════
def fig_sym_xa():
    fig, ax = plt.subplots(figsize=(5.8, 4.1))
    a_c, cy, a, b = 0.95, 0.10, 0.92, 0.70
    X, Y = ellipse(a_c, cy, a, b)
    ax.fill(X, Y, color=FILL, alpha=0.22, lw=0, zorder=1)
    ax.plot(X, Y, color=CURVE, lw=2.2, zorder=5)
    ax.plot([a_c, a_c], [cy - b - 0.3, cy + b + 0.3], color=AUX, lw=1.4,
            ls="--", zorder=4)
    tag(ax, a_c, cy + b + 0.42, r"$x=a$", AUX, fs=10.5)

    x0 = 1.50
    xr = 2 * a_c - x0
    dot(ax, x0, cy, TAN, 7); dot(ax, xr, cy, TAN, 7)
    ax.plot([xr, x0], [cy, cy], color=CHORD, lw=1.4, ls=":", zorder=6)
    tag(ax, x0, cy, r"$(x,y)$", TAN, dx=6, dy=16, fs=10)
    tag(ax, xr, cy, r"$(2a-x,y)$", TAN, dx=-18, dy=16, fs=10)
    tag(ax, a_c, cy - b - 0.16, r"$x=a$ 右侧为 $D_1$", AUX, fs=9.5)

    ax.set_xlim(-0.25, 2.15); ax.set_ylim(-0.85, 1.25)
    bare(ax, r"$x$", r"$y$", "关于 $x=a$ 对称", ticks=False)
    fig.savefig(SAVE + "di-sym-xa.png")
    plt.close(fig)
    print("di-sym-xa.png")


def fig_sym_xaxis():
    fig, ax = plt.subplots(figsize=(5.7, 4.1))
    a, b = 0.95, 0.70
    X, Y = ellipse(0, 0, a, b)
    ax.fill(X, Y, color=FILL, alpha=0.22, lw=0, zorder=1)
    ax.plot(X, Y, color=CURVE, lw=2.2, zorder=5)
    ax.plot([-a - 0.30, a + 0.30], [0, 0], color=AUX, lw=1.4, ls="--", zorder=4)
    tag(ax, a + 0.42, 0, r"$x$ 轴", AUX, fs=10)

    x0, y0 = 0.55, 0.38
    dot(ax, x0, y0, TAN, 7); dot(ax, x0, -y0, TAN, 7)
    ax.plot([x0, x0], [-y0, y0], color=CHORD, lw=1.4, ls=":", zorder=6)
    tag(ax, x0, y0, r"$(x,y)$", TAN, dx=22, dy=12, fs=10)
    tag(ax, x0, -y0, r"$(x,-y)$", TAN, dx=26, dy=-12, fs=10)
    tag(ax, -0.35, 0.42, r"$D$", CURVE, fs=12)

    ax.set_xlim(-1.35, 1.55); ax.set_ylim(-1.15, 1.15)
    bare(ax, None, None, "关于 $x$ 轴对称", ticks=False)
    fig.savefig(SAVE + "di-sym-xaxis.png")
    plt.close(fig)
    print("di-sym-xaxis.png")


def fig_sym_ya():
    fig, ax = plt.subplots(figsize=(5.6, 4.4))
    a_c, cx, a, b = 0.95, 0.05, 0.92, 0.70
    X, Y = ellipse(cx, a_c, a, b)
    ax.fill(X, Y, color=FILL, alpha=0.22, lw=0, zorder=1)
    ax.plot(X, Y, color=CURVE, lw=2.2, zorder=5)
    ax.plot([cx - a - 0.30, cx + a + 0.30], [a_c, a_c], color=AUX, lw=1.4,
            ls="--", zorder=4)
    tag(ax, cx - a - 0.16, a_c + 0.20, r"$y=a$", AUX, fs=10.5)

    x0, y0 = 0.52, 1.34
    yr = 2 * a_c - y0
    dot(ax, x0, y0, TAN, 7); dot(ax, x0, yr, TAN, 7)
    ax.plot([x0, x0], [yr, y0], color=CHORD, lw=1.4, ls=":", zorder=6)
    tag(ax, x0, y0, r"$(x,y)$", TAN, dx=24, dy=10, fs=10)
    tag(ax, x0, yr, r"$(x,2a-y)$", TAN, dx=26, dy=-10, fs=10)
    tag(ax, -0.42, 1.30, r"$D$", CURVE, fs=12)

    ax.set_xlim(-1.45, 1.60); ax.set_ylim(-0.20, 2.05)
    bare(ax, None, None, "关于 $y=a$ 对称", ticks=False)
    fig.savefig(SAVE + "di-sym-ya.png")
    plt.close(fig)
    print("di-sym-ya.png")


def fig_sym_origin():
    fig, ax = plt.subplots(figsize=(5.6, 4.4))
    a, b = 0.92, 0.70
    X, Y = ellipse(0, 0, a, b)
    ax.fill(X, Y, color=FILL, alpha=0.22, lw=0, zorder=1)
    ax.plot(X, Y, color=CURVE, lw=2.2, zorder=5)
    ax.plot([-a - 0.3, a + 0.3], [0, 0], color=AUX, lw=1.2, ls="--", zorder=4)
    ax.plot([0, 0], [-b - 0.3, b + 0.3], color=AUX, lw=1.2, ls="--", zorder=4)

    x0, y0 = 0.50, 0.40
    dot(ax, x0, y0, TAN, 7); dot(ax, -x0, -y0, TAN, 7)
    ax.plot([-x0, x0], [-y0, y0], color=CHORD, lw=1.4, ls=":", zorder=6)
    tag(ax, x0, y0, r"$(x,y)$", TAN, dx=24, dy=12, fs=10)
    tag(ax, -x0, -y0, r"$(-x,-y)$", TAN, dx=-26, dy=-12, fs=10)
    tag(ax, 0, 0, r"$O$", PT, dx=-20, dy=-16, fs=10.5)
    tag(ax, -0.40, 0.44, r"$D$", CURVE, fs=12)

    ax.set_xlim(-1.30, 1.30); ax.set_ylim(-1.15, 1.15)
    bare(ax, None, None, "关于原点对称", ticks=False)
    fig.savefig(SAVE + "di-sym-origin.png")
    plt.close(fig)
    print("di-sym-origin.png")


# ═══════════════════════════════════════════════════════════
# 11. 关于 y=x 对称 / 轮换对称性
# ═══════════════════════════════════════════════════════════
def fig_sym_yx():
    fig, ax = plt.subplots(figsize=(5.4, 4.8))
    x = np.linspace(0, 1, 400)
    ax.fill_between(x, x ** 2, np.sqrt(x), color=FILL, alpha=0.24, lw=0,
                    zorder=1)
    ax.plot(x, x ** 2, color=CURVE, lw=2.2, zorder=5)
    ax.plot(x, np.sqrt(x), color=PUR, lw=2.2, zorder=5)
    ax.plot([0, 1.08], [0, 1.08], color=AUX, lw=1.4, ls="--", zorder=4)
    tag(ax, 1.02, 0.94, r"$y=x$", AUX, dx=10, dy=8, fs=10.5)

    x0, y0 = 0.70, 0.60
    dot(ax, x0, y0, TAN, 7); dot(ax, y0, x0, TAN, 7)
    ax.plot([y0, x0], [x0, y0], color=CHORD, lw=1.4, ls=":", zorder=6)
    tag(ax, x0, y0, r"$(x,y)$", TAN, dx=18, dy=-14, fs=10)
    tag(ax, y0, x0, r"$(y,x)$", TAN, dx=-18, dy=14, fs=10)
    tag(ax, 0.34, 0.30, r"$D$", CURVE, fs=12)

    ax.set_xlim(-0.06, 1.20); ax.set_ylim(-0.06, 1.20)
    bare(ax, r"$x$", r"$y$", "关于 $y=x$ 对称", ticks=False)
    fig.savefig(SAVE + "di-sym-yx.png")
    plt.close(fig)
    print("di-sym-yx.png")


def fig_sym_cyclic():
    fig, ax = plt.subplots(figsize=(5.4, 4.8))
    tt = np.linspace(0, np.pi / 2, 240)
    ax.fill(np.concatenate(([0], np.cos(tt), [0])),
            np.concatenate(([0], np.sin(tt), [0])),
            color=FILL, alpha=0.24, lw=0, zorder=1)
    ax.plot(np.cos(tt), np.sin(tt), color=CURVE, lw=2.2, zorder=5)
    ax.plot([0, 0], [0, 1], color=CURVE, lw=1.8, zorder=5)
    ax.plot([0, 1], [0, 0], color=CURVE, lw=1.8, zorder=5)
    ax.plot([0, 1.10], [0, 1.10], color=AUX, lw=1.4, ls="--", zorder=4)
    tag(ax, 1.06, 1.00, r"$y=x$", AUX, dx=10, dy=8, fs=10.5)

    x0, y0 = 0.78, 0.44
    dot(ax, x0, y0, TAN, 7); dot(ax, y0, x0, TAN, 7)
    ax.plot([y0, x0], [x0, y0], color=CHORD, lw=1.4, ls=":", zorder=6)
    tag(ax, x0, y0, r"$(x,y)$", TAN, dx=20, dy=-14, fs=10)
    tag(ax, y0, x0, r"$(y,x)$", TAN, dx=-22, dy=14, fs=10)
    tag(ax, 1.03, 0.44, r"$\frac{1}{2}\iint_D[f(x,y)+f(y,x)]\,\mathrm{d}\sigma$",
        PT, fs=9.5, box=True)

    ax.set_xlim(-0.06, 1.52); ax.set_ylim(-0.06, 1.30)
    bare(ax, r"$x$", r"$y$", "轮换对称性", ticks=False)
    fig.savefig(SAVE + "di-sym-cyclic.png")
    plt.close(fig)
    print("di-sym-cyclic.png")


# ═══════════════════════════════════════════════════════════
# 12. 比大小四区域
# ═══════════════════════════════════════════════════════════
def fig_compare_regions():
    tt = np.linspace(0, 2 * np.pi, 400)
    L4 = (np.cos(tt), np.sqrt(2) * np.sin(tt))
    s2 = np.sqrt(2)

    fig, axes = plt.subplots(2, 2, figsize=(7.4, 7.2))
    fig.subplots_adjust(wspace=0.16, hspace=0.30)

    cases = [
        ("(A) $D_1:\ x^2+y^2\leq1$", (np.cos(tt), np.sin(tt)), CURVE,
         "$f>0$ 全部"),
        ("(B) $D_2:\ x^2+y^2\leq2$", (s2 * np.cos(tt), s2 * np.sin(tt)), VIO,
         "$f<0$ 在 $D_2-D_4$"),
        ("(C) $D_3:\ x^2+2y^2\leq2$", (s2 * np.cos(tt), np.sin(tt)), PUR,
         "与 $D_4$ 关于 $y=x$ 互换"),
        ("(D) $D_4:\ 2x^2+y^2\leq2$", (np.cos(tt), s2 * np.sin(tt)), CHORD,
         "$f>0$ 全部"),
    ]
    for ax, (title, (Xr, Yr), col, note) in zip(axes.ravel(), cases):
        ax.plot(L4[0], L4[1], color=AUX, lw=1.3, ls="--", zorder=4)
        ax.fill(Xr, Yr, color=FILL, alpha=0.22, lw=0, zorder=1)
        ax.plot(Xr, Yr, color=col, lw=2.2, zorder=5)
        tag(ax, 0, 1.86, "$f=0$（$L_4$）", AUX, fs=9)
        tag(ax, 0, -1.86, note, col, fs=9.5)
        ax.set_xlim(-2.05, 2.05); ax.set_ylim(-2.05, 2.05)
        bare(ax, None, None, title, ticks=False, tfs=11)

    fig.savefig(SAVE + "di-compare-regions.png")
    plt.close(fig)
    print("di-compare-regions.png")


# ═══════════════════════════════════════════════════════════
# 13. 古鲁金定理示意
# ═══════════════════════════════════════════════════════════
def fig_pappus():
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 4.3))
    fig.subplots_adjust(wspace=0.16)

    # 左：平面区域 + 旋转轴 + 形心到轴的距离
    ax = axes[0]
    x = np.linspace(0, 2 * np.pi, 500)
    ax.fill_between(x, 0, np.sin(x), color=FILL, alpha=0.24, lw=0, zorder=1)
    ax.plot(x, np.sin(x), color=CURVE, lw=2.2, zorder=5)
    ax.plot([0, 2 * np.pi], [0, 0], color=PT, lw=1.8, zorder=5)
    ax.plot([-0.6, 1.7], [0.6, -1.7], color=AUX, lw=1.4, ls="--", zorder=4)
    tag(ax, 0.34, -1.02, r"$L:\ y=-x$", AUX, fs=10)

    P = (np.pi, 0.0)
    Q = (np.pi / 2, -np.pi / 2)
    ax.plot([P[0], Q[0]], [P[1], Q[1]], color=CHORD, lw=1.8, ls=":", zorder=6)
    dot(ax, *P, TAN, 8)
    tag(ax, P[0], P[1], r"$\bar P(\pi,0)$", TAN, dx=6, dy=20, fs=10)
    tag(ax, 0.5 * (P[0] + Q[0]) + 0.06, 0.5 * (P[1] + Q[1]) + 0.10,
        r"$r=\frac{\pi}{\sqrt{2}}$", CHORD, dx=-44, dy=42, fs=10)
    tag(ax, np.pi / 2, 0.55, r"$S=4$", CURVE, fs=11)

    ax.set_xlim(-0.75, 2 * np.pi + 0.35)
    ax.set_ylim(-np.pi / 2 - 0.35, 1.45)
    bare(ax, r"$x$", r"$y$", "平面区域 $D$", tfs=11)

    # 右：旋转一周，形心画出的圆
    ax = axes[1]
    r0, sr = 1.35, 0.42
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(r0 * np.cos(th), r0 * np.sin(th), color=AUX, lw=1.3, ls="--",
            zorder=4)
    ax.plot([-r0 - 0.9, r0 + 0.9], [0, 0], color=PT, lw=1.8, zorder=5)
    tag(ax, r0 + 0.75, 0, r"$L$", PT, fs=11)
    for sgn in (+1, -1):
        ax.plot(sgn * r0 + sr * np.cos(th), sr * np.sin(th), color=CURVE,
                lw=1.8, zorder=5)
    ax.add_patch(plt.Rectangle((0 - 0.30, r0 - 0.30), 0.60, 0.60,
                               fc=FILL, ec=CURVE, lw=1.8, alpha=0.45, zorder=6))
    dot(ax, 0, r0, TAN, 7)
    tag(ax, 0, r0, r"$D$（形心绕行一周）", TAN, dx=0, dy=26, fs=10)
    tag(ax, r0 * np.cos(2.55) - 0.10, r0 * np.sin(2.55) - 0.16,
        r"$2\pi r$", AUX, fs=10)
    tag(ax, 0, -r0 - 0.72, r"$V=2\pi S\,r$", PT, fs=11.5)

    ax.set_xlim(-r0 - 1.15, r0 + 1.15)
    ax.set_ylim(-r0 - 1.05, r0 + 0.85)
    bare(ax, None, None, "旋转体（竖截面示意）", ticks=False, tfs=11)

    fig.savefig(SAVE + "di-pappus.png")
    plt.close(fig)
    print("di-pappus.png")


# ═══════════════════════════════════════════════════════════
# 14. 组合区域形心（月牙）
# ═══════════════════════════════════════════════════════════
def fig_composite_centroid():
    fig, ax = plt.subplots(figsize=(7.0, 4.0))
    big_t = np.linspace(0, np.pi, 300)
    sml_t = np.linspace(0, np.pi, 300)
    big_x, big_y = 2 + 2 * np.cos(big_t), 2 * np.sin(big_t)
    sml_x, sml_y = 1 + np.cos(sml_t), np.sin(sml_t)

    Xs = np.concatenate([big_x, [2.0], sml_x[::-1]])
    Ys = np.concatenate([big_y, [0.0], sml_y[::-1]])
    ax.fill(Xs, Ys, color=FILL, alpha=0.26, lw=0, zorder=2)
    ax.plot(Xs, Ys, color=CURVE, lw=2.2, zorder=5)
    ax.plot([0, 4.2], [0, 0], color=PT, lw=1.8, zorder=5)

    th = np.linspace(0, 2 * np.pi, 400)
    for cx, R, col in ((2, 2, AUX), (1, 1, AUX)):
        ax.plot(cx + R * np.cos(th), R * np.sin(th), color=col, lw=1.1,
                ls=":", zorder=3)
    dot(ax, 2, 0, PT, 6); dot(ax, 1, 0, PT, 6)
    tag(ax, 2, 0, r"$(2,0)$", PT, dx=0, dy=-16, fs=9.5)
    tag(ax, 1, 0, r"$(1,0)$", PT, dx=0, dy=-16, fs=9.5)
    tag(ax, 3.10, 1.66, r"$R=2$", CURVE, fs=10)
    tag(ax, 0.34, 1.08, r"$r=1$", PUR, fs=10)

    xb, yb = 7 / 3, 28 / (9 * np.pi)
    dot(ax, xb, yb, CHORD, 9)
    tag(ax, xb, yb, r"$(\frac{7}{3},\ \frac{28}{9\pi})$", CHORD,
        dx=30, dy=22, fs=11, box=True)

    ax.set_xlim(-0.35, 4.45); ax.set_ylim(-0.55, 2.35)
    bare(ax, r"$x$", r"$y$",
         r"$D$：大圆减小的第一象限部分（月牙形）", tfs=11.5)
    fig.savefig(SAVE + "di-composite-centroid.png")
    plt.close(fig)
    print("di-composite-centroid.png")


# ═══════════════════════════════════════════════════════════
# 15. 黎曼和识别（矩形 [0,1]x[0,2] 上的取点与网格）
# ═══════════════════════════════════════════════════════════
def fig_riemann():
    fig, ax = plt.subplots(figsize=(5.0, 5.0))
    n = 5
    dx, dy = 1.0 / n, 2.0 / n

    ax.fill([0, 1, 1, 0], [0, 0, 2, 2], color=FILL, alpha=0.16, lw=0, zorder=1)
    for i in range(n + 1):
        ax.plot([i * dx] * 2, [0, 2], color=AUX, lw=0.8, ls=":", zorder=3)
    for j in range(n + 1):
        ax.plot([0, 1], [j * dy] * 2, color=AUX, lw=0.8, ls=":", zorder=3)
    ax.plot([0, 1, 1, 0, 0], [0, 0, 2, 2, 0], color=CURVE, lw=2.3, zorder=5)

    for i in range(1, n + 1):
        for j in range(1, n + 1):
            ax.plot(i * dx, (2 * j - 1) / n, "o", color=CHORD, ms=5.2,
                    mec="white", mew=0.8, zorder=8)

    # 一个高亮单元格 + 取点
    ax.add_patch(plt.Rectangle((3 * dx, 2 * dy), dx, dy, fc=TAN, ec=TAN,
                               lw=1.4, alpha=0.35, zorder=6))
    dot(ax, 4 * dx, 1.0, CHORD, 9, z=9)
    tag(ax, 4 * dx, 1.0, r"$(x_i,y_j)$", CHORD, dx=34, dy=-16, fs=10.5)

    # 步长标注
    ax.annotate("", xy=(dx, -0.13), xytext=(0, -0.13),
                arrowprops=dict(arrowstyle="<|-|>", color=PT, lw=1.3,
                                mutation_scale=11), zorder=8)
    tag(ax, dx / 2, -0.26, r"$\Delta x=\frac{1}{n}$", PT, fs=10.5)
    ax.annotate("", xy=(-0.10, dy), xytext=(-0.10, 0),
                arrowprops=dict(arrowstyle="<|-|>", color=PT, lw=1.3,
                                mutation_scale=11), zorder=8)
    tag(ax, -0.30, dy / 2, r"$\Delta y=\frac{2}{n}$", PT, fs=10.5)

    tag(ax, 0.50, 1.92, r"$D:\,[0,1]\times[0,2]$", CURVE, fs=10)
    tag(ax, 0.5, -0.62, r"$\frac{1}{n^{2}}=\frac{1}{2}\,\Delta x\,\Delta y$", CHORD,
        fs=12, box=True)
    tag(ax, 0.5, 2.22, r"$x_i=\frac{i}{n},\quad y_j=\frac{2j-1}{n}$", PT, fs=11)

    ax.set_xlim(-0.42, 1.18); ax.set_ylim(-0.88, 2.35)
    bare(ax, r"$x$", r"$y$", "黎曼和：分割、取点、求和", tfs=11.5)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1])
    ax.set_yticks([0, 0.5, 1.0, 1.5, 2.0])

    fig.savefig(SAVE + "di-riemann2.png")
    plt.close(fig)
    print("di-riemann2.png")


if __name__ == "__main__":
    for fn in (fig_xy_type, fig_swap_order, fig_arcsin, fig_polar_3cases,
               fig_polar_annulus, fig_jacobian, fig_quarter_circle,
               fig_triangle_sub, fig_sym_oddeven, fig_sym_xa, fig_sym_xaxis,
               fig_sym_ya, fig_sym_origin, fig_sym_yx, fig_sym_cyclic,
               fig_compare_regions, fig_pappus, fig_composite_centroid,
               fig_riemann):
        fn()
    print("all done")
