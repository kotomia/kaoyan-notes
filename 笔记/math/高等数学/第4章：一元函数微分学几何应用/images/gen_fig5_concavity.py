"""Generate Figures 5.2–5.5 for 凹凸性、拐点与重要结论."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np
import os

SAVE = os.path.dirname(os.path.abspath(__file__)) + os.sep

# ═══════════════════════════════════════════════════════════════════════
# THEME A: Tufte Blue — Figure 5.2
# ═══════════════════════════════════════════════════════════════════════
def fig5_2():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
        "font.size": 12, "axes.titlesize": 14, "axes.labelsize": 12,
        "legend.fontsize": 9.5, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
        "figure.dpi": 150, "savefig.dpi": 200,
        "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
        "mathtext.fontset": "stix", "axes.unicode_minus": False,
    })
    CURVE   = "#2166AC"
    ACCENT  = "#B2182B"
    GRAY    = "#555555"
    LGRAY   = "#AAAAAA"
    AUX     = "#92C5DE"
    EMPH    = "#FF7F00"
    BG      = "white"
    GRID_A  = 0.35

    def style(ax, title, xl=r"$x$", yl=r"$y$"):
        ax.set_title(title, fontweight="bold", pad=12)
        ax.set_xlabel(xl); ax.set_ylabel(yl)
        for sp in ["top", "right"]:
            ax.spines[sp].set_visible(False)
        ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.6)
        ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.6)
        ax.grid(True, ls=":", alpha=GRID_A)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # ── (a) 凹函数 y = x^2 ──
    x1, x2_pt = -2, 2
    x = np.linspace(-2.6, 2.6, 400)
    y = x**2
    ax1.plot(x, y, color=CURVE, lw=2.2, label=r"$y=x^2$（凹函数）")

    # Points A and B
    fx1, fx2 = x1**2, x2_pt**2
    ax1.plot(x1, fx1, "o", color=ACCENT, ms=11, mec=BG, mew=1.3, zorder=10)
    ax1.plot(x2_pt, fx2, "o", color=ACCENT, ms=11, mec=BG, mew=1.3, zorder=10)

    # Chord AB (dashed)
    ax1.plot([x1, x2_pt], [fx1, fx2], "--", color=GRAY, lw=1.6, label=r"弦 $AB$")

    # Midpoint of chord (above curve)
    mx = (x1 + x2_pt) / 2
    chord_mid = (fx1 + fx2) / 2
    curve_mid = mx**2

    ax1.plot(mx, chord_mid, "s", color=ACCENT, ms=10, mec=BG, mew=1.3, zorder=10)
    ax1.plot(mx, curve_mid, "D", color=EMPH, ms=10, mec=BG, mew=1.3, zorder=10)

    # Vertical dashed from curve to chord
    ax1.plot([mx, mx], [curve_mid, chord_mid], ":", color=GRAY, lw=1.2)

    # Annotations
    ax1.annotate(r"$A(x_1,f(x_1))$", xy=(x1, fx1), xytext=(-65, -15),
                 textcoords="offset points", fontsize=11, fontweight="bold", color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.1,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=ACCENT, alpha=0.88))
    ax1.annotate(r"$B(x_2,f(x_2))$", xy=(x2_pt, fx2), xytext=(25, -15),
                 textcoords="offset points", fontsize=11, fontweight="bold", color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.1,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=ACCENT, alpha=0.88))
    ax1.annotate(r"弦中点 $M_c$", xy=(mx, chord_mid), xytext=(35, 20),
                 textcoords="offset points", fontsize=10.5, fontweight="bold", color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.1,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=ACCENT, alpha=0.88))
    ax1.annotate(r"曲线中点 $M_f$", xy=(mx, curve_mid), xytext=(-55, 30),
                 textcoords="offset points", fontsize=10.5, fontweight="bold", color=EMPH,
                 arrowprops=dict(arrowstyle="->", color=EMPH, lw=1.1,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=EMPH, alpha=0.88))

    # Inequality annotation (math)
    ax1.text(0.5, 0.08,
             r"$f\!\left(\frac{x_1+x_2}{2}\right) < \frac{f(x_1)+f(x_2)}{2}$",
             transform=ax1.transAxes, fontsize=13, ha="center", va="bottom",
             color=CURVE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.4", fc=BG, ec=CURVE, alpha=0.90))

    ax1.set_xlim(-2.8, 2.8); ax1.set_ylim(-0.5, 7.2)
    style(ax1, "(a) 凹函数 — 弦在中点上方")

    # ── (b) 凸函数 y = -x^2 ──
    x = np.linspace(-2.6, 2.6, 400)
    y = -x**2
    ax2.plot(x, y, color=CURVE, lw=2.2, label=r"$y=-x^2$（凸函数）")

    fx1, fx2 = -x1**2, -x2_pt**2
    ax2.plot(x1, fx1, "o", color=ACCENT, ms=11, mec=BG, mew=1.3, zorder=10)
    ax2.plot(x2_pt, fx2, "o", color=ACCENT, ms=11, mec=BG, mew=1.3, zorder=10)

    ax2.plot([x1, x2_pt], [fx1, fx2], "--", color=GRAY, lw=1.6, label=r"弦 $AB$")

    chord_mid = (fx1 + fx2) / 2
    curve_mid = -mx**2

    ax2.plot(mx, chord_mid, "s", color=ACCENT, ms=10, mec=BG, mew=1.3, zorder=10)
    ax2.plot(mx, curve_mid, "D", color=EMPH, ms=10, mec=BG, mew=1.3, zorder=10)
    ax2.plot([mx, mx], [chord_mid, curve_mid], ":", color=GRAY, lw=1.2)

    ax2.annotate(r"$A(x_1,f(x_1))$", xy=(x1, fx1), xytext=(-65, 18),
                 textcoords="offset points", fontsize=11, fontweight="bold", color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.1,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=ACCENT, alpha=0.88))
    ax2.annotate(r"$B(x_2,f(x_2))$", xy=(x2_pt, fx2), xytext=(25, 18),
                 textcoords="offset points", fontsize=11, fontweight="bold", color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.1,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=ACCENT, alpha=0.88))
    ax2.annotate(r"弦中点 $M_c$", xy=(mx, chord_mid), xytext=(35, -30),
                 textcoords="offset points", fontsize=10.5, fontweight="bold", color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.1,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=ACCENT, alpha=0.88))
    ax2.annotate(r"曲线中点 $M_f$", xy=(mx, curve_mid), xytext=(-55, -30),
                 textcoords="offset points", fontsize=10.5, fontweight="bold", color=EMPH,
                 arrowprops=dict(arrowstyle="->", color=EMPH, lw=1.1,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=EMPH, alpha=0.88))

    ax2.text(0.5, 0.92,
             r"$f\!\left(\frac{x_1+x_2}{2}\right) > \frac{f(x_1)+f(x_2)}{2}$",
             transform=ax2.transAxes, fontsize=13, ha="center", va="top",
             color=CURVE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.4", fc=BG, ec=CURVE, alpha=0.90))

    ax2.set_xlim(-2.8, 2.8); ax2.set_ylim(-7.2, 0.5)
    style(ax2, "(b) 凸函数 — 弦在中点下方")

    fig.suptitle("图 5.2  凹凸性的中点定义（琴生定义）", fontsize=15, fontweight="bold", y=1.01)
    fig.tight_layout()
    fig.savefig(SAVE + "fig5-2-concavity-definition.png")
    plt.close(fig)
    print("Saved fig5-2-concavity-definition.png")


# ═══════════════════════════════════════════════════════════════════════
# THEME E: Nordic Frost — Figure 5.3
# ═══════════════════════════════════════════════════════════════════════
def fig5_3():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
        "font.size": 12, "axes.titlesize": 14, "axes.labelsize": 12,
        "legend.fontsize": 9.5, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
        "figure.dpi": 150, "savefig.dpi": 200,
        "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
        "savefig.facecolor": "#F0F4F8", "axes.facecolor": "#F0F4F8",
        "mathtext.fontset": "stix", "axes.unicode_minus": False,
    })
    CURVE   = "#2C7A7B"
    ACCENT  = "#E15554"
    GRAY    = "#4A5568"
    LGRAY   = "#A0AEC0"
    AUX     = "#81E6D9"
    EMPH    = "#F6AD55"
    BG      = "#F0F4F8"
    GRID_A  = 0.30

    def style(ax, title, xl=r"$x$", yl=r"$y$"):
        ax.set_title(title, fontweight="bold", pad=12)
        ax.set_xlabel(xl); ax.set_ylabel(yl)
        for sp in ["top", "right"]:
            ax.spines[sp].set_visible(False)
        ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.5)
        ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.5)
        ax.grid(True, ls=":", alpha=GRID_A)

    fig, ax = plt.subplots(figsize=(8, 5))

    # y = x^2
    x = np.linspace(-0.8, 3.2, 400)
    y = x**2
    ax.plot(x, y, color=CURVE, lw=2.4, label=r"$y=x^2$（凹函数）", zorder=5)

    # Tangent point at x0 = 1.2
    x0 = 1.2
    y0 = x0**2
    slope = 2 * x0  # f'(x) = 2x

    # Tangent line: y = f(x0) + f'(x0)(x - x0) = x0^2 + 2x0*(x - x0)
    x_tan = np.linspace(-0.5, 2.8, 300)
    y_tan = y0 + slope * (x_tan - x0)
    ax.plot(x_tan, y_tan, "--", color=ACCENT, lw=1.8,
            label=r"切线 $y=f(x_0)+f'(x_0)(x-x_0)$", zorder=4)

    # Tangency point
    ax.plot(x0, y0, "o", color=ACCENT, ms=12, mec=BG, mew=1.5, zorder=10)

    # Annotation: tangency point
    ax.annotate(r"$(x_0,f(x_0))$", xy=(x0, y0), xytext=(35, -22),
                textcoords="offset points", fontsize=11, fontweight="bold",
                color=ACCENT,
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.35", fc=BG, ec=ACCENT, alpha=0.90))

    # Inequality annotation
    ax.text(2.15, 3.0,
            r"$f(x_0)+f'(x_0)(x-x_0) < f(x)$",
            fontsize=12, color=CURVE, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.4", fc=BG, ec=CURVE, alpha=0.90))

    # Vertical distance indicator at x=2.4
    x_demo = 2.4
    y_curve = x_demo**2
    y_tangent = y0 + slope * (x_demo - x0)
    ax.plot([x_demo, x_demo], [y_tangent, y_curve], ":", color=GRAY, lw=1.3)
    ax.annotate("切线在\n曲线下方", xy=(x_demo, (y_tangent + y_curve)/2),
                fontsize=10, color=GRAY, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.25", fc=BG, ec=GRAY, alpha=0.85))

    ax.set_xlim(-0.9, 3.4); ax.set_ylim(-0.8, 7.5)
    style(ax, "图 5.3  凹函数中切线在曲线下方")
    ax.legend(loc="upper left", framealpha=0.92, fontsize=9.5)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-3-tangent-definition.png")
    plt.close(fig)
    print("Saved fig5-3-tangent-definition.png")


# ═══════════════════════════════════════════════════════════════════════
# THEME B: Warm Earth — Figure 5.4
# ═══════════════════════════════════════════════════════════════════════
def fig5_4():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
        "font.size": 12, "axes.titlesize": 14, "axes.labelsize": 12,
        "legend.fontsize": 9.5, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
        "figure.dpi": 150, "savefig.dpi": 200,
        "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
        "savefig.facecolor": "#FDF6E3", "axes.facecolor": "#FDF6E3",
        "mathtext.fontset": "stix", "axes.unicode_minus": False,
    })
    CURVE   = "#8B4513"
    ACCENT  = "#B22222"
    GRAY    = "#5C4033"
    LGRAY   = "#C4A882"
    AUX     = "#6B8E23"
    EMPH    = "#CD853F"
    BG      = "#FDF6E3"
    GRID_A  = 0.25

    def style(ax, title, xl=r"$x$", yl=r"$y$"):
        ax.set_title(title, fontweight="bold", pad=12)
        ax.set_xlabel(xl); ax.set_ylabel(yl)
        for sp in ["top", "right"]:
            ax.spines[sp].set_visible(False)
        ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.6)
        ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.6)
        ax.grid(True, ls=":", alpha=GRID_A)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # ── (a) y = x^3, inflection at (0,0), f''(0)=0 ──
    x = np.linspace(-1.8, 1.8, 400)
    y = x**3
    y_max = 1.8**3

    # Blue shade left region (凸, f''<0)
    x_left = np.linspace(-1.8, 0, 200)
    ax1.fill_between(x_left, -6, x_left**3, alpha=0.10, color=CURVE)
    # Green shade right region (凹, f''>0)
    x_right = np.linspace(0, 1.8, 200)
    ax1.fill_between(x_right, x_right**3, 6, alpha=0.10, color=AUX)

    ax1.plot(x, y, color=CURVE, lw=2.4, zorder=5)
    ax1.plot(0, 0, "o", color=ACCENT, ms=12, mec=BG, mew=1.5, zorder=10)

    ax1.annotate(r"拐点 $(0,0)$", xy=(0, 0), xytext=(55, -28),
                 textcoords="offset points", fontsize=11, fontweight="bold",
                 color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=ACCENT, alpha=0.90))

    ax1.text(-1.2, 1.2, r"$x<0$: $f''(x)=6x<0$" + "\n" + "凸区间",
             fontsize=11, color=CURVE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=CURVE, alpha=0.88))
    ax1.text(0.5, 1.2, r"$x>0$: $f''(x)=6x>0$" + "\n" + "凹区间",
             fontsize=11, color=AUX, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=AUX, alpha=0.88))

    ax1.text(0.5, -0.88,
             r"$f''(0)=0$（拐点必要条件满足）",
             fontsize=10.5, color=GRAY, fontstyle="italic",
             bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=GRAY, alpha=0.85))

    ax1.set_xlim(-2.0, 2.0); ax1.set_ylim(-6.2, 6.2)
    style(ax1, r"(a) $y=x^3$：$f''(0)=0$，拐点 $(0,0)$")

    # ── (b) y = x^{1/3}, inflection at (0,0), f''(0) DNE ──
    x_pos = np.linspace(0, 2.6, 300)
    x_neg = np.linspace(-2.6, 0, 300)
    y_pos = np.cbrt(x_pos)
    y_neg = np.cbrt(x_neg)

    # Green shade left (凹, f''>0)
    ax2.fill_between(x_neg, -1.8, y_neg, alpha=0.10, color=AUX)
    # Right shade (凸, f''<0)
    ax2.fill_between(x_pos, y_pos, 1.8, alpha=0.10, color=CURVE)

    ax2.plot(x_neg, y_neg, color=CURVE, lw=2.4, zorder=5)
    ax2.plot(x_pos, y_pos, color=CURVE, lw=2.4, zorder=5)
    ax2.plot(0, 0, "o", color=ACCENT, ms=12, mec=BG, mew=1.5, zorder=10)

    ax2.annotate(r"拐点 $(0,0)$", xy=(0, 0), xytext=(60, -30),
                 textcoords="offset points", fontsize=11, fontweight="bold",
                 color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2,
                                 connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=ACCENT, alpha=0.90))

    ax2.text(-1.6, 0.6,
             r"$x<0$: $f''(x)>0$" + "\n" + "凹区间",
             fontsize=11, color=AUX, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=AUX, alpha=0.88))
    ax2.text(0.6, -0.6,
             r"$x>0$: $f''(x)<0$" + "\n" + "凸区间",
             fontsize=11, color=CURVE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=CURVE, alpha=0.88))

    ax2.text(0.02, -0.92,
             r"$f''(0)$ 不存在（拐点必要条件不满足但仍是拐点）",
             fontsize=9.5, color=GRAY, fontstyle="italic",
             bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=GRAY, alpha=0.85))

    ax2.set_xlim(-2.8, 2.8); ax2.set_ylim(-1.8, 1.8)
    style(ax2, r"(b) $y=\sqrt[3]{x}$：$f''(0)$ 不存在，拐点 $(0,0)$")

    fig.suptitle("图 5.4  拐点的两种来源", fontsize=15, fontweight="bold", y=1.01)
    fig.tight_layout()
    fig.savefig(SAVE + "fig5-4-inflection-sources.png")
    plt.close(fig)
    print("Saved fig5-4-inflection-sources.png")


# ═══════════════════════════════════════════════════════════════════════
# THEME D: Minimalist Ink — Figure 5.5
# ═══════════════════════════════════════════════════════════════════════
def fig5_5():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
        "font.size": 12, "axes.titlesize": 14, "axes.labelsize": 12,
        "legend.fontsize": 9.5, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
        "figure.dpi": 150, "savefig.dpi": 200,
        "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
        "mathtext.fontset": "stix", "axes.unicode_minus": False,
    })
    CURVE   = "#111111"
    ACCENT  = "#CC0000"
    GRAY    = "#444444"
    LGRAY   = "#999999"
    AUX     = "#666666"
    EMPH    = "#DDDDDD"
    BG      = "white"
    GRID_A  = 0.0

    def style(ax, title, xl=r"$x$", yl=r"$y$"):
        ax.set_title(title, fontweight="bold", pad=12)
        ax.set_xlabel(xl); ax.set_ylabel(yl)
        for sp in ["top", "right"]:
            ax.spines[sp].set_visible(False)
        ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.6)
        ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.6)
        ax.grid(False)

    fig, ax = plt.subplots(figsize=(8.5, 5.5))

    # Split domain for shading
    xL = np.linspace(-3.0, 0, 300)
    xR = np.linspace(0, 3.0, 300)
    yL = np.cbrt(xL)
    yR = np.cbrt(xR)

    # Left region: 凹 (light green shade)
    ax.fill_between(xL, -2.0, yL, alpha=0.12, color="#228B22",
                    label=r"$x<0$：凹区间 $(f''>0)$")
    # Right region: 凸 (light red shade)
    ax.fill_between(xR, yR, 2.0, alpha=0.12, color="#B22222",
                    label=r"$x>0$：凸区间 $(f''<0)$")

    # Curve
    ax.plot(xL, yL, color=CURVE, lw=2.6, zorder=5)
    ax.plot(xR, yR, color=CURVE, lw=2.6, zorder=5)

    # Inflection point
    ax.plot(0, 0, "o", color=ACCENT, ms=14, mec=BG, mew=2.0, zorder=10)

    # Annotations
    ax.annotate(r"拐点 $(0,0)$", xy=(0, 0), xytext=(70, -35),
                textcoords="offset points", fontsize=12, fontweight="bold",
                color=ACCENT,
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.4,
                                connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.35", fc=BG, ec=ACCENT, alpha=0.92))

    # Region labels
    ax.text(-1.8, 0.65,
            r"$x<0\;$：$f''(x)>0$ 凹",
            fontsize=12, color="#228B22", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.4", fc=BG, ec="#228B22", alpha=0.90))
    ax.text(1.0, -0.85,
            r"$x>0\;$：$f''(x)<0$ 凸",
            fontsize=12, color="#B22222", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.4", fc=BG, ec="#B22222", alpha=0.90))

    # Formula reminder
    ax.text(0.98, 0.96,
            r"$y=\sqrt[3]{x},\; y''=-\frac{2}{9}x^{-5/3}$",
            transform=ax.transAxes, fontsize=11, color=GRAY,
            ha="right", va="top", fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=GRAY, alpha=0.88))

    ax.set_xlim(-3.2, 3.2); ax.set_ylim(-2.0, 2.0)
    style(ax, r"图 5.5  $y=\sqrt[3]{x}$ 的凹凸性与拐点")

    # Legend at bottom
    ax.legend(loc="lower right", framealpha=0.92, fontsize=10, frameon=True,
              edgecolor=GRAY)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-5-cuberoot-concavity.png")
    plt.close(fig)
    print("Saved fig5-5-cuberoot-concavity.png")


if __name__ == "__main__":
    fig5_2()
    fig5_3()
    fig5_4()
    fig5_5()
    print("Done — all 4 figures saved.")
