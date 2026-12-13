"""Regenerate 3 figures — UltraPlot v6 (vibrant colors, no grid, CJK)."""
import matplotlib; matplotlib.use("Agg")
import numpy as np
import os
import ultraplot as uplt

# ═══════════════ UltraPlot Global Config ═══════════════
uplt.rc.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Microsoft YaHei', 'SimHei', 'DejaVu Sans'],
    'mathtext.fontset': 'stix',
    'axes.unicode_minus': False,
    'pdf.fonttype': 42,
    'ps.fonttype': 42,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.08,
    'grid': False,           # NO grid
    'title.weight': 'bold',
    'title.size': 14,
    'meta.width': 1.0,       # spine linewidth
})

SAVE = os.path.dirname(os.path.abspath(__file__)) + os.sep

# ═══════════════ Colors (vibrant, hand-picked) ═══════════════
# Fig 5.8: warm palette
C58 = {'curve': '#E74C3C', 'accent': '#2980B9', 'emph': '#27AE60', 'note': '#7F8C8D'}
# Fig 5.9: cool palette
C59 = {'curve': '#1ABC9C', 'accent': '#E67E22', 'aux': '#9B59B6', 'emph': '#E74C3C', 'note': '#7F8C8D'}
# Fig 5.10: sunset palette
C510 = {'curve': '#F39C12', 'accent': '#2C3E50', 'aux': '#16A085', 'note': '#7F8C8D'}


def mark_point(ax, x, y, label, color, offset=(14, 14), fs=9.5, marker='o', ms=8):
    """Annotated special point."""
    ax.plot(x, y, marker, color=color, ms=ms, mec='white', mew=1.0, zorder=10)
    ax.annotate(label, xy=(x, y), xytext=offset, textcoords='offset points',
                fontsize=fs, fontweight='bold', color=color,
                arrowprops=dict(arrowstyle='->', color=color, lw=1.0,
                                connectionstyle='arc3,rad=0.2'),
                bbox=dict(boxstyle='round,pad=0.25', fc='white', ec=color, alpha=0.85))


# ═══════════════ Fig 5.8: y=x^x (x>0) — CORRECTED ═══════════════
def gen_5_8():
    fig, ax = uplt.subplots(figsize=(6.8, 4.6))

    # x^x behavior: x→0+ → 1, min at 1/e≈0.368 (y≈0.692), then grows super-exp
    x = np.linspace(0.001, 3.8, 1200)
    y = x**x
    ax.plot(x, y, color=C58['curve'], lw=2.2, zorder=5, label=r'$y=x^x\;(x>0)$')

    # Hollow point at x=0: limit = 1
    ax.plot(0, 1, 'o', color=C58['curve'], ms=9, mfc='white', mec=C58['curve'], mew=2.0, zorder=9)
    ax.annotate(r'$\lim_{x\to 0^+}x^x=1$', xy=(0.02, 1.01), fontsize=9.5,
                color=C58['curve'], va='bottom',
                bbox=dict(boxstyle='round,pad=0.25', fc='white', ec=C58['curve'], alpha=0.85))

    # Minimum at x=1/e
    xe = 1/np.e; ye = xe**xe  # ≈0.692
    mark_point(ax, xe, ye, r'极小值 $(\frac{1}{e},\,e^{-1/e})$',
               C58['accent'], offset=(50, -18), fs=9.5)

    # Concavity note
    ax.text(2.6, 10.5, r"$y''>0$ 恒成立，处处凹", fontsize=10, color=C58['note'], ha='center',
            bbox=dict(boxstyle='round,pad=0.3', fc='white', ec=C58['note'], alpha=0.80))

    # Reference line y=1
    ax.axhline(y=1, color=C58['note'], lw=0.7, ls=':', alpha=0.5)

    ax.format(
        title=r'$y=x^x\;(x>0)$ 的图像',
        xlim=(-0.15, 4.0), ylim=(0.55, 13),
        xlabel=r'$x$', ylabel=r'$y$',
        grid=False,
    )
    ax.legend(loc='upper left', frameon=False, fontsize=10)
    fig.savefig(SAVE + 'fig5-8-x-to-x.png')
    uplt.close(fig)
    print('  fig5-8 [UltraPlot] saved')


# ═══════════════ Fig 5.9: y=e^x/x — with asymptotes ═══════════════
def gen_5_9():
    fig, ax = uplt.subplots(figsize=(7.5, 5.0))

    # Left branch: x < 0
    xL = np.linspace(-4.0, -0.05, 800)
    yL = np.exp(xL) / xL
    ax.plot(xL, yL, color=C59['curve'], lw=2.2, zorder=5)
    # Right branch: x > 0
    xR = np.linspace(0.05, 4.5, 800)
    yR = np.exp(xR) / xR
    ax.plot(xR, yR, color=C59['curve'], lw=2.2, zorder=5, label=r'$y=e^x/x$')

    # Vertical asymptote x=0
    ax.axvline(x=0, color=C59['accent'], lw=1.8, ls=(0, (5, 3)), alpha=0.85, zorder=4,
               label=r'铅直渐近线 $x=0$')

    # Horizontal asymptote y=0 for x→-∞
    xh = np.linspace(-4.3, -1.0, 100)
    ax.plot(xh, np.zeros_like(xh), '--', color=C59['aux'], lw=1.6, alpha=0.85, zorder=4,
            label=r'水平渐近线 $y=0$')

    # Minimum at (1, e)
    mark_point(ax, 1, np.e, r'极小值 $(1,\,e)$', C59['accent'], offset=(44, -20), fs=10)

    # Concavity regions
    ax.text(-3.0, -3.5, r"$x<0$: $y''<0$ 凸", fontsize=10, color=C59['emph'],
            bbox=dict(boxstyle='round,pad=0.3', fc='white', ec=C59['emph'], alpha=0.85))
    ax.text(3.0, 9.0, r"$x>0$: $y''>0$ 凹", fontsize=10, color=C59['curve'],
            bbox=dict(boxstyle='round,pad=0.3', fc='white', ec=C59['curve'], alpha=0.85))

    ax.format(
        title=r'$y=e^x/x$ 的图像',
        xlim=(-4.3, 4.8), ylim=(-16, 18),
        xlabel=r'$x$', ylabel=r'$y$',
        grid=False,
    )
    ax.legend(loc='upper left', frameon=True, framealpha=0.85, fontsize=9, edgecolor='#CCCCCC')
    fig.savefig(SAVE + 'fig5-9-ex-over-x.png')
    uplt.close(fig)
    print('  fig5-9 [UltraPlot] saved')


# ═══════════════ Fig 5.10: r=sin²θ Cartesian ═══════════════
def gen_5_10():
    fig, ax = uplt.subplots(figsize=(7.0, 4.5))

    th = np.linspace(0, np.pi, 800)
    r = np.sin(th)**2
    ax.plot(th, r, color=C510['curve'], lw=2.2, zorder=5, label=r'$r=\sin^2\theta$')

    # Maximum
    mark_point(ax, np.pi/2, 1, r'极大值 $(\pi/2,\,1)$', C510['accent'], offset=(26, -20), fs=10)

    # Inflection points
    mark_point(ax, np.pi/4, 0.5, r'拐点 $(\pi/4,\,1/2)$', C510['aux'], offset=(38, 30), fs=9)
    mark_point(ax, 3*np.pi/4, 0.5, r'拐点 $(3\pi/4,\,1/2)$', C510['aux'], offset=(-72, 30), fs=9)

    # Custom x ticks
    ax.format(
        title=r'$r=\sin^2\theta$ 的直角坐标图像',
        xlim=(-0.1, np.pi+0.1), ylim=(-0.05, 1.18),
        xlabel=r'$\theta$', ylabel=r'$r$',
        xticks=[0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi],
        xticklabels=['0', r'$\pi/4$', r'$\pi/2$', r'$3\pi/4$', r'$\pi$'],
        grid=False,
    )
    ax.legend(loc='upper right', frameon=False, fontsize=10)
    fig.savefig(SAVE + 'fig5-10-sin2theta-cartesian.png')
    uplt.close(fig)
    print('  fig5-10 [UltraPlot] saved')


# ═══════════════ Main ═══════════════
if __name__ == '__main__':
    print('Regenerating 3 figures with UltraPlot (vibrant, no grid)...')
    gen_5_8()
    gen_5_9()
    gen_5_10()
    print('Done — 3 figures regenerated.')
