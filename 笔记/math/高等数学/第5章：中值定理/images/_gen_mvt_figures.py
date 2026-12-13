"""Generate 4 MVT figures for Chapter 5: 中值定理 — CJK fixed."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np
import scienceplots
import seaborn as sns

# ═══════════════ LAYER 1: SciencePlots Baseline ═══════════════
plt.style.use(['science', 'no-latex'])

# ═══════════════ LAYER 2: Seaborn Fine Control ═══════════════
sns.set_context("paper", font_scale=1.1)
sns.despine(offset=10)

# ═══════════════ CJK font setup ═══════════════
CJK_FONT = "Microsoft YaHei"
# Verify font exists
available = [f.name for f in fm.fontManager.ttflist]
if CJK_FONT not in available:
    CJK_FONT = "SimHei"

# ═══════════════ rcParams ═══════════════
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
    "savefig.pad_inches": 0.08,
})

SAVE = "<VAULT>/笔记/math/高等数学/第五章：中值定理/images/"

# ═══════════════ Palettes (rotate per figure) ═══════════════
P1 = ['#E69F00','#56B4E9','#009E73','#F0E442','#0072B2','#D55E00','#CC79A7','#000000']
P2 = ['#4477AA','#EE6677','#228833','#CCBB44','#66CCEE','#AA3377','#BBBBBB']
P3 = ['#332288','#88CCEE','#44AA99','#117733','#DDCC77','#CC6677','#AA4499','#882255']
P4 = sns.color_palette("colorblind").as_hex()

LGRAY = "#AAAAAA"
GRAY  = "#555555"

def style_ax(ax, title, xlabel=r"$x$", ylabel=r"$y$"):
    ax.set_title(title, fontweight="bold", pad=12, fontfamily=CJK_FONT)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.5)
    ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.5)
    ax.grid(True, ls=":", alpha=0.25)
    # Force CJK font on tick labels too
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontfamily(CJK_FONT)

def mark_point(ax, x, y, label, color, offset=(18, 18)):
    ax.plot(x, y, "o", color=color, ms=11, mec="white", mew=1.3, zorder=10)
    ax.annotate(label, xy=(x, y), xytext=offset, textcoords="offset points",
                fontsize=11.5, fontweight="bold", color=color,
                fontfamily=CJK_FONT,
                arrowprops=dict(arrowstyle="->", color=color, lw=1.2,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.35", fc="white",
                          ec=color, alpha=0.88))


# ═══════════════════════════════════════════════════════════════
# Figure 1: Rolle's Theorem
# ═══════════════════════════════════════════════════════════════
def fig_rolle():
    CURVE  = P1[0]; ACCENT = P1[1]; DARK = P1[7]

    fig, ax = plt.subplots(figsize=(6.5, 4.6))
    a, b = 0, 4
    xi = 2.0
    x = np.linspace(a, b, 400)
    f = -(x - 2)**2 + 4

    ax.plot(x, f, color=CURVE, lw=2.2, label=r"$y=f(x)$", zorder=5)

    xi_y = f[np.argmin(np.abs(x - xi))]
    tan_x = np.linspace(xi - 0.9, xi + 0.9, 100)
    tan_y = np.full_like(tan_x, xi_y)
    ax.plot(tan_x, tan_y, color=ACCENT, lw=2.5, ls="-", zorder=8,
            label=r"切线 $(f'(\xi)=0)$")

    ax.plot(a, f[0], "o", color=DARK, ms=10, zorder=10)
    ax.plot(b, f[-1], "o", color=DARK, ms=10, zorder=10)
    mark_point(ax, xi, xi_y, r"$\xi$", color=ACCENT, offset=(-10, -35))

    ax.annotate(r"$a$", xy=(a, -0.5), fontsize=13, fontweight="bold",
                ha="center", color=DARK)
    ax.annotate(r"$b$", xy=(b, -0.5), fontsize=13, fontweight="bold",
                ha="center", color=DARK)
    ax.annotate(r"$f(a)=f(b)$", xy=(0.5, f[0] + 0.3), fontsize=11, color=DARK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.7))

    for xv in [a, b, xi]:
        ax.axvline(x=xv, ymin=0, ymax=0.92, color=LGRAY, lw=0.8, ls="--", alpha=0.5)
    ax.axhline(y=f[0], xmin=0.02, xmax=0.98, color=LGRAY, lw=0.8, ls="--", alpha=0.4)

    ax.set_xlim(a - 0.3, b + 0.3)
    ax.set_ylim(-1.0, 5.2)
    style_ax(ax, "Rolle定理 — 罗尔定理", xlabel=r"$x$", ylabel=r"$f(x)$")
    ax.legend(frameon=False, loc="upper right", fontsize=10,
              prop=fm.FontProperties(family=CJK_FONT, size=10))

    fig.tight_layout()
    fig.savefig(SAVE + "fig-rolle.png")
    plt.close(fig)
    print("Saved fig-rolle.png")


# ═══════════════════════════════════════════════════════════════
# Figure 2: Lagrange MVT
# ═══════════════════════════════════════════════════════════════
def fig_lagrange():
    CURVE  = P2[0]; ACCENT = P2[1]; DARK = "#333333"

    fig, ax = plt.subplots(figsize=(6.5, 4.6))
    a, b = 0.3, 3.7
    f_a, f_b = 1.2, 2.8
    sec_slope = (f_b - f_a) / (b - a)
    xi = 2.0
    c = 0.08
    x = np.linspace(a, b, 400)
    f = c * (x - xi)**3 + sec_slope * (x - a) + f_a

    ax.plot(x, f, color=CURVE, lw=2.2, label=r"$y=f(x)$", zorder=5)

    # Secant
    sec_x = np.linspace(a - 0.2, b + 0.2, 100)
    sec_y = sec_slope * (sec_x - a) + f_a
    ax.plot(sec_x, sec_y, color=ACCENT, lw=1.8, ls="--", zorder=6,
            label=r"弦 (斜率 = $\frac{f(b)-f(a)}{b-a}$)")

    # Tangent
    f_xi = np.interp(xi, x, f)
    tan_x = np.linspace(xi - 0.9, xi + 0.9, 100)
    tan_y = sec_slope * (tan_x - xi) + f_xi
    ax.plot(tan_x, tan_y, color=ACCENT, lw=2.5, ls="-", zorder=8,
            label=r"切线 (平行于弦)")

    ax.plot(a, f_a, "o", color=DARK, ms=10, zorder=10)
    ax.plot(b, f_b, "o", color=DARK, ms=10, zorder=10)
    mark_point(ax, xi, f_xi, r"$\xi$", color=ACCENT, offset=(-10, -35))

    ax.annotate(r"$a$", xy=(a, f_a - 0.22), fontsize=13, fontweight="bold",
                ha="center", color=DARK)
    ax.annotate(r"$b$", xy=(b, f_b - 0.22), fontsize=13, fontweight="bold",
                ha="center", color=DARK)
    ax.annotate(r"$(a,\,f(a))$", xy=(a + 0.15, f_a + 0.1), fontsize=10, color=DARK)
    ax.annotate(r"$(b,\,f(b))$", xy=(b - 0.3, f_b + 0.1), fontsize=10, color=DARK)

    for xv in [a, b, xi]:
        ax.axvline(x=xv, ymin=0, ymax=0.92, color=LGRAY, lw=0.8, ls="--", alpha=0.5)

    ax.set_xlim(a - 0.4, b + 0.4)
    ax.set_ylim(f_a - 0.5, f_b + 0.7)
    style_ax(ax, "Lagrange定理 — 拉格朗日中值定理", xlabel=r"$x$", ylabel=r"$f(x)$")
    ax.legend(frameon=False, loc="upper left", fontsize=9,
              prop=fm.FontProperties(family=CJK_FONT, size=9))

    fig.tight_layout()
    fig.savefig(SAVE + "fig-lagrange.png")
    plt.close(fig)
    print("Saved fig-lagrange.png")


# ═══════════════════════════════════════════════════════════════
# Figure 3: Cauchy MVT
# ═══════════════════════════════════════════════════════════════
def fig_cauchy():
    CURVE  = P3[0]; ACCENT = P3[5]; DARK = "#333333"

    fig, ax = plt.subplots(figsize=(6.5, 4.6))
    a_t, b_t = 0.5, 3.5
    xi_t = 2.2
    t = np.linspace(a_t, b_t, 400)
    g = 2 * np.sin(t) + 0.5 * t
    f = 1.5 * np.cos(t) + 0.8 * t

    ax.plot(g, f, color=CURVE, lw=2.2, label=r"$(g(t),\,f(t))$", zorder=5)

    g_a, f_a = g[0], f[0]
    g_b, f_b = g[-1], f[-1]

    # Secant
    ax.plot([g_a, g_b], [f_a, f_b], color=ACCENT, lw=1.8, ls="--", zorder=6,
            label=r"弦 $AB$")

    # Tangent at xi
    xi_idx = np.argmin(np.abs(t - xi_t))
    g_xi, f_xi = g[xi_idx], f[xi_idx]
    dg = np.gradient(g, t)
    df = np.gradient(f, t)
    slope_tan = df[xi_idx] / dg[xi_idx]

    tan_g = np.linspace(g_xi - 0.55, g_xi + 0.55, 100)
    tan_f = slope_tan * (tan_g - g_xi) + f_xi
    ax.plot(tan_g, tan_f, color=ACCENT, lw=2.5, ls="-", zorder=8,
            label=r"切线 ($\xi$ 处)")

    ax.plot(g_a, f_a, "o", color=DARK, ms=11, zorder=10)
    ax.plot(g_b, f_b, "o", color=DARK, ms=11, zorder=10)
    mark_point(ax, g_xi, f_xi, r"$\xi$", color=ACCENT, offset=(20, -30))

    ax.annotate(r"$A\,(g(a),f(a))$", xy=(g_a + 0.12, f_a - 0.12),
                fontsize=11, color=DARK)
    ax.annotate(r"$B\,(g(b),f(b))$", xy=(g_b - 0.3, f_b + 0.12),
                fontsize=11, color=DARK)

    ax.set_xlim(min(g) - 0.5, max(g) + 0.5)
    ax.set_ylim(min(f) - 0.5, max(f) + 0.5)
    style_ax(ax, "Cauchy定理 — 柯西中值定理", xlabel=r"$g$", ylabel=r"$f$")
    ax.legend(frameon=False, loc="lower right", fontsize=9,
              prop=fm.FontProperties(family=CJK_FONT, size=9))

    fig.tight_layout()
    fig.savefig(SAVE + "fig-cauchy.png")
    plt.close(fig)
    print("Saved fig-cauchy.png")


# ═══════════════════════════════════════════════════════════════
# Figure 4: Taylor's Theorem
# ═══════════════════════════════════════════════════════════════
def fig_taylor():
    C_SIN  = P4[0]; C_P1 = P4[1]; C_P3 = P4[3]; C_P5 = P4[2]
    DARK = "#333333"

    fig, ax = plt.subplots(figsize=(7.0, 5.0))

    x = np.linspace(-4, 4, 500)
    sin_x = np.sin(x)

    ax.plot(x, sin_x, color=C_SIN, lw=2.5, label=r"$f(x)=\sin x$", zorder=5)

    p1 = x
    p3 = x - x**3 / 6
    p5 = x - x**3 / 6 + x**5 / 120

    ax.plot(x, p1, color=C_P1, lw=1.8, ls="--", dashes=(6, 3),
            label=r"1阶: $T_1(x)=x$", zorder=4)
    ax.plot(x, p3, color=C_P3, lw=1.8, ls="-.",
            label=r"3阶: $T_3(x)=x-x^3/3!$", zorder=4)
    ax.plot(x, p5, color=C_P5, lw=1.8, ls=":",
            label=r"5阶: $T_5(x)=x-x^3/3!+x^5/5!$", zorder=4)

    mark_point(ax, 0, 0, r"$x_0=0$", color=DARK, offset=(25, -28))

    ax.fill_between(x, -0.03, 0.03, color="#EEEEEE", alpha=0.35, zorder=0)

    ax.set_xlim(-4, 4)
    ax.set_ylim(-1.8, 1.8)
    style_ax(ax, "Taylor定理 — 泰勒中值定理 (麦克劳林展开)",
             xlabel=r"$x$", ylabel=r"$y$")
    ax.legend(frameon=False, loc="upper right", fontsize=9, ncol=2,
              prop=fm.FontProperties(family=CJK_FONT, size=9))

    fig.tight_layout()
    fig.savefig(SAVE + "fig-taylor.png")
    plt.close(fig)
    print("Saved fig-taylor.png")


if __name__ == "__main__":
    fig_rolle()
    fig_lagrange()
    fig_cauchy()
    fig_taylor()
    print("All figures generated.")
