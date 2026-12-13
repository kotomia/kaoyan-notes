"""Generate Figure for Example 5.9 — asymptotes of y = 1/x + ln(1+e^x)."""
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

# ── Tol Bright palette (cycle from earlier Okabe-Ito) ──
P = ['#4477AA', '#EE6677', '#228833', '#CCBB44',
     '#66CCEE', '#AA3377', '#BBBBBB']
CURVE  = P[0]   # blue
ASYMPT = P[1]   # red - asymptote lines
OBLIQUE = P[2]  # green - oblique asymptote
GRAY   = "#555555"
LGRAY  = "#AAAAAA"
SAVE   = r"<VAULT>\笔记\math\高等数学\第四章：一元函数微分学几何应用\images" + "\\"

def style_ax(ax, title, xl=r"$x$", yl=r"$y$"):
    ax.set_title(title, fontweight="bold", pad=12)
    ax.set_xlabel(xl); ax.set_ylabel(yl)
    ax.axhline(y=0, color=LGRAY, lw=0.6, ls="--", alpha=0.4)
    ax.axvline(x=0, color=LGRAY, lw=0.6, ls="--", alpha=0.4)
    ax.grid(True, ls=":", alpha=0.2)

# ── Main figure ──
fig, ax = plt.subplots(figsize=(8, 5.5))

# Left branch: x < 0
xL = np.linspace(-5.5, -0.06, 600)
yL = 1/xL + np.log(1 + np.exp(xL))
ax.plot(xL, yL, color=CURVE, lw=1.8, zorder=5)

# Right branch: x > 0
xR = np.linspace(0.06, 6.0, 600)
yR = 1/xR + np.log(1 + np.exp(xR))
ax.plot(xR, yR, color=CURVE, lw=1.8, label=r"$y=\frac{1}{x}+\ln(1+e^x)$", zorder=5)

# ── Asymptote 1: vertical x = 0 ──
ax.axvline(x=0, color=ASYMPT, lw=1.5, ls=(0, (5, 3)), alpha=0.85, zorder=4,
           label=r"铅直渐近线 $x=0$")

# ── Asymptote 2: horizontal y = 0 (x → -∞) ──
# Plot only in the left region
x_horiz = np.linspace(-5.8, -1.5, 100)
ax.plot(x_horiz, np.zeros_like(x_horiz), color=ASYMPT, lw=1.5, ls="--", alpha=0.85,
        zorder=4, label=r"水平渐近线 $y=0$  ($x\to -\infty$)")

# ── Asymptote 3: oblique y = x (x → +∞) ──
x_obl = np.linspace(2.0, 6.2, 100)
ax.plot(x_obl, x_obl, color=OBLIQUE, lw=1.5, ls="--", alpha=0.85, zorder=4,
        label=r"斜渐近线 $y=x$  ($x\to +\infty$)")

# ── Annotations ──
# Vertical asymptote annotation
ax.annotate(r"铅直渐近线 $x=0$", xy=(0, -4.5), xytext=(1.3, -5.5),
            fontsize=10, fontweight="bold", color=ASYMPT,
            arrowprops=dict(arrowstyle="->", color=ASYMPT, lw=1.0,
                            connectionstyle="arc3,rad=-0.2"),
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=ASYMPT, alpha=0.88))

# Horizontal asymptote annotation
ax.annotate(r"$y=0$ ($x\to -\infty$)", xy=(-4.5, 0), xytext=(-3.5, 0.8),
            fontsize=10, fontweight="bold", color=ASYMPT,
            arrowprops=dict(arrowstyle="->", color=ASYMPT, lw=1.0,
                            connectionstyle="arc3,rad=0.2"),
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=ASYMPT, alpha=0.88))

# Oblique asymptote annotation
ax.annotate(r"$y=x$ ($x\to +\infty$)", xy=(4.5, 4.5), xytext=(3.5, 6.0),
            fontsize=10, fontweight="bold", color=OBLIQUE,
            arrowprops=dict(arrowstyle="->", color=OBLIQUE, lw=1.0,
                            connectionstyle="arc3,rad=-0.2"),
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=OBLIQUE, alpha=0.88))

# Divergence arrows near x=0
ax.annotate(r"$y\to +\infty$", xy=(0.15, 12), fontsize=9, color=GRAY, fontstyle="italic")
ax.annotate(r"$y\to -\infty$", xy=(-0.25, -12), fontsize=9, color=GRAY, fontstyle="italic",
            va="top")

ax.set_xlim(-5.8, 6.4)
ax.set_ylim(-13, 13)
style_ax(ax, r"例 5.9  $y=\frac{1}{x}+\ln(1+e^x)$  的三条渐近线")

# Legend — custom position
ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8.5,
          edgecolor=LGRAY)

fig.tight_layout()
fig.savefig(SAVE + "ex5-9-asymptotes.png")
plt.close(fig)
print("Saved ex5-9-asymptotes.png")
