"""Regenerate ALL chapter figures — v4 clean color schemes."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _figure_style import next_style, C, style_ax, mark_point, reset_cycle, GRAY, LGRAY

SAVE = os.path.dirname(os.path.abspath(__file__)) + os.sep


# ═══════════════ 5.2: Concavity midpoint definition ═══════════════
def gen_5_2():
    s = next_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    x = np.linspace(-2.6, 2.6, 400)
    x1, x2p = -2, 2
    mx = (x1+x2p)/2

    # (a) Concave y=x^2
    ax1.plot(x, x**2, color=C(s,"curve"), lw=2.6, label=r"$y=x^2$ (凹)")
    ax1.plot(x1, x1**2, "o", color=C(s,"accent"), ms=12, mec="white", mew=1.8, zorder=10)
    ax1.plot(x2p, x2p**2, "o", color=C(s,"accent"), ms=12, mec="white", mew=1.8, zorder=10)
    ax1.plot([x1,x2p], [x1**2,x2p**2], "--", color=C(s,"aux"), lw=1.8, label=r"弦 $AB$")
    ax1.plot(mx, (x1**2+x2p**2)/2, "s", color=C(s,"accent"), ms=11, mec="white", mew=1.5, zorder=10)
    ax1.plot(mx, mx**2, "D", color=C(s,"emph"), ms=11, mec="white", mew=1.5, zorder=10)
    ax1.plot([mx,mx], [mx**2, (x1**2+x2p**2)/2], ":", color=GRAY, lw=1.5)
    ax1.annotate(r"$A$", xy=(x1,x1**2), xytext=(-55,-15), fontsize=11, fontweight="bold",
                 color=C(s,"accent"), arrowprops=dict(arrowstyle="->",color=C(s,"accent"),lw=1.3,connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"accent"),alpha=0.90))
    ax1.annotate(r"$B$", xy=(x2p,x2p**2), xytext=(25,-15), fontsize=11, fontweight="bold",
                 color=C(s,"accent"), arrowprops=dict(arrowstyle="->",color=C(s,"accent"),lw=1.3,connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"accent"),alpha=0.90))
    ax1.text(0.5,0.07, r"$f\!\left(\frac{x_1+x_2}{2}\right)<\frac{f(x_1)+f(x_2)}{2}$",
             transform=ax1.transAxes, fontsize=13, ha="center", fontweight="bold", color=C(s,"curve"),
             bbox=dict(boxstyle="round,pad=0.4",fc="white",ec=C(s,"curve"),alpha=0.90))
    ax1.set_xlim(-2.8,2.8); ax1.set_ylim(-0.5,7.2)
    style_ax(ax1, "(a) 凹函数 — 弦在中点上方")

    # (b) Convex y=-x^2
    ax2.plot(x, -x**2, color=C(s,"curve"), lw=2.6, label=r"$y=-x^2$ (凸)")
    ax2.plot(x1, -x1**2, "o", color=C(s,"accent"), ms=12, mec="white", mew=1.8, zorder=10)
    ax2.plot(x2p, -x2p**2, "o", color=C(s,"accent"), ms=12, mec="white", mew=1.8, zorder=10)
    ax2.plot([x1,x2p], [-x1**2,-x2p**2], "--", color=C(s,"aux"), lw=1.8)
    ax2.plot(mx, (-x1**2-x2p**2)/2, "s", color=C(s,"accent"), ms=11, mec="white", mew=1.5, zorder=10)
    ax2.plot(mx, -mx**2, "D", color=C(s,"emph"), ms=11, mec="white", mew=1.5, zorder=10)
    ax2.plot([mx,mx], [(-x1**2-x2p**2)/2, -mx**2], ":", color=GRAY, lw=1.5)
    ax2.annotate(r"$A$", xy=(x1,-x1**2), xytext=(-55,18), fontsize=11, fontweight="bold",
                 color=C(s,"accent"), arrowprops=dict(arrowstyle="->",color=C(s,"accent"),lw=1.3,connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"accent"),alpha=0.90))
    ax2.annotate(r"$B$", xy=(x2p,-x2p**2), xytext=(25,18), fontsize=11, fontweight="bold",
                 color=C(s,"accent"), arrowprops=dict(arrowstyle="->",color=C(s,"accent"),lw=1.3,connectionstyle="arc3,rad=0.25"),
                 bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"accent"),alpha=0.90))
    ax2.text(0.5,0.92, r"$f\!\left(\frac{x_1+x_2}{2}\right)>\frac{f(x_1)+f(x_2)}{2}$",
             transform=ax2.transAxes, fontsize=13, ha="center", fontweight="bold", color=C(s,"curve"),
             bbox=dict(boxstyle="round,pad=0.4",fc="white",ec=C(s,"curve"),alpha=0.90))
    ax2.set_xlim(-2.8,2.8); ax2.set_ylim(-7.2,0.5)
    style_ax(ax2, "(b) 凸函数 — 弦在中点下方")

    fig.suptitle("图 5.2  凹凸性的中点定义", fontsize=16, fontweight="bold", y=1.01)
    fig.tight_layout()
    fig.savefig(SAVE + "fig5-2-concavity-definition.png")
    plt.close(fig)
    print(f"  5.2 [{s['name']}]")


# ═══════════════ 5.3: Tangent definition ═══════════════
def gen_5_3():
    s = next_style()
    fig, ax = plt.subplots(figsize=(8.5, 5.5))

    x = np.linspace(-0.8, 3.4, 400)
    ax.plot(x, x**2, color=C(s,"curve"), lw=2.8, zorder=5, label=r"$y=x^2$ (凹函数)")

    x0, y0 = 1.2, 1.44
    k = 2*x0
    xt = np.linspace(-0.5, 2.9, 300)
    ax.plot(xt, y0 + k*(xt-x0), "--", color=C(s,"accent"), lw=2.4, zorder=4, label="切线")

    ax.plot(x0, y0, "o", color=C(s,"accent"), ms=13, mec="white", mew=2, zorder=10)
    ax.annotate(r"$(x_0,f(x_0))$", xy=(x0,y0), xytext=(38,-28), fontsize=12, fontweight="bold",
                color=C(s,"accent"),
                arrowprops=dict(arrowstyle="->",color=C(s,"accent"),lw=1.5,connectionstyle="arc3,rad=0.3"),
                bbox=dict(boxstyle="round,pad=0.4",fc="white",ec=C(s,"accent"),alpha=0.92))

    # Vertical distance
    xd = 2.5
    yt = y0 + k*(xd-x0); yc = xd**2
    ax.plot([xd,xd], [yt, yc], ":", color=GRAY, lw=1.8)
    ax.annotate("切线在曲线下方\n(凹函数特征)", xy=(xd, (yt+yc)/2), fontsize=11, color=GRAY,
                ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.35",fc="white",ec=GRAY,alpha=0.88))

    # Formula box
    ax.text(0.98, 0.12, r"$f(x_0)+f'(x_0)(x-x_0) < f(x)$",
            transform=ax.transAxes, fontsize=13, ha="right", color=C(s,"curve"),
            fontweight="bold", bbox=dict(boxstyle="round,pad=0.5",fc="white",ec=C(s,"curve"),alpha=0.92))

    ax.set_xlim(-0.9, 3.6); ax.set_ylim(-0.8, 8.0)
    style_ax(ax, "图 5.3  凹函数中切线在曲线下方")
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=11, edgecolor=LGRAY)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-3-tangent-definition.png")
    plt.close(fig)
    print(f"  5.3 [{s['name']}]")


# ═══════════════ 5.4: Two sources of inflection ═══════════════
def gen_5_4():
    s = next_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.2))

    # (a) y=x^3
    x = np.linspace(-1.8, 1.8, 400)
    xL = np.linspace(-1.8, 0, 200); xR = np.linspace(0, 1.8, 200)
    ax1.fill_between(xL, -6, xL**3, alpha=0.10, color=C(s,"curve"))
    ax1.fill_between(xR, xR**3, 6, alpha=0.10, color=C(s,"aux"))
    ax1.plot(x, x**3, color=C(s,"curve"), lw=2.6, zorder=5)
    mark_point(ax1, 0, 0, r"拐点 $(0,0)$", C(s,"accent"), offset=(55,-28))
    ax1.text(-1.1, 1.5, r"$x<0$: $f''(x)=6x<0$"+"\n"+"凸区间", fontsize=11,
             color=C(s,"curve"), fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.35",fc="white",ec=C(s,"curve"),alpha=0.90))
    ax1.text(0.5, 1.5, r"$x>0$: $f''(x)=6x>0$"+"\n"+"凹区间", fontsize=11,
             color=C(s,"aux"), fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.35",fc="white",ec=C(s,"aux"),alpha=0.90))
    ax1.text(0.5, -1.0, r"$f''(0)=0$", fontsize=10, color=GRAY, fontstyle="italic",
             bbox=dict(boxstyle="round,pad=0.25",fc="white",ec=GRAY,alpha=0.85))
    ax1.set_xlim(-2.0,2.0); ax1.set_ylim(-6.5,6.5)
    style_ax(ax1, r"(a) $y=x^3$: $f''(0)=0$，拐点 $(0,0)$")

    # (b) y=cbrt(x)
    xn = np.linspace(-2.6, 0, 300); xp = np.linspace(0, 2.6, 300)
    ax2.fill_between(xn, -1.8, np.cbrt(xn), alpha=0.10, color=C(s,"aux"))
    ax2.fill_between(xp, np.cbrt(xp), 1.8, alpha=0.10, color=C(s,"curve"))
    ax2.plot(xn, np.cbrt(xn), color=C(s,"curve"), lw=2.6, zorder=5)
    ax2.plot(xp, np.cbrt(xp), color=C(s,"curve"), lw=2.6, zorder=5)
    mark_point(ax2, 0, 0, r"拐点 $(0,0)$", C(s,"accent"), offset=(60,-30))
    ax2.text(-1.5, 0.7, r"$x<0$: $f''>0$ 凹", fontsize=11,
             color=C(s,"aux"), fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.35",fc="white",ec=C(s,"aux"),alpha=0.90))
    ax2.text(0.6, -0.7, r"$x>0$: $f''<0$ 凸", fontsize=11,
             color=C(s,"curve"), fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.35",fc="white",ec=C(s,"curve"),alpha=0.90))
    ax2.text(0.02, -1.0, r"$f''(0)$ 不存在（仍是拐点）", fontsize=9.5, color=GRAY,
             fontstyle="italic", bbox=dict(boxstyle="round,pad=0.25",fc="white",ec=GRAY,alpha=0.85))
    ax2.set_xlim(-2.8,2.8); ax2.set_ylim(-1.8,1.8)
    style_ax(ax2, r"(b) $y=\sqrt[3]{x}$: $f''(0)$不存在，拐点 $(0,0)$")

    fig.suptitle("图 5.4  拐点的两种来源", fontsize=16, fontweight="bold", y=1.01)
    fig.tight_layout()
    fig.savefig(SAVE + "fig5-4-inflection-sources.png")
    plt.close(fig)
    print(f"  5.4 [{s['name']}]")


# ═══════════════ 5.5: Cuberoot concavity ═══════════════
def gen_5_5():
    s = next_style()
    fig, ax = plt.subplots(figsize=(8.5, 5.5))

    xL = np.linspace(-3.0, 0, 300); xR = np.linspace(0, 3.0, 300)

    ax.fill_between(xL, -2.0, np.cbrt(xL), alpha=0.12, color=C(s,"aux"),
                    label=r"$x<0$：凹区间 $(f''>0)$")
    ax.fill_between(xR, np.cbrt(xR), 2.0, alpha=0.12, color=C(s,"accent"),
                    label=r"$x>0$：凸区间 $(f''<0)$")
    ax.plot(xL, np.cbrt(xL), color=C(s,"curve"), lw=2.8, zorder=5)
    ax.plot(xR, np.cbrt(xR), color=C(s,"curve"), lw=2.8, zorder=5)

    mark_point(ax, 0, 0, r"拐点 $(0,0)$", C(s,"emph"), offset=(70,-35))

    ax.text(-1.8, 0.7, r"$x<0$: $f''(x)>0$  凹", fontsize=12,
            color=C(s,"aux"), fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.45",fc="white",ec=C(s,"aux"),alpha=0.92))
    ax.text(1.0, -0.9, r"$x>0$: $f''(x)<0$  凸", fontsize=12,
            color=C(s,"accent"), fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.45",fc="white",ec=C(s,"accent"),alpha=0.92))
    ax.text(0.98, 0.96, r"$y=\sqrt[3]{x},\; y''=-\frac{2}{9}x^{-5/3}$",
            transform=ax.transAxes, fontsize=11, color=GRAY, ha="right", va="top",
            fontstyle="italic", bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=GRAY,alpha=0.85))

    ax.set_xlim(-3.2,3.2); ax.set_ylim(-2.0,2.0)
    style_ax(ax, r"图 5.5  $y=\sqrt[3]{x}$ 的凹凸性与拐点")
    ax.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=10.5, edgecolor=LGRAY)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-5-cuberoot-concavity.png")
    plt.close(fig)
    print(f"  5.5 [{s['name']}]")


# ═══════════════ ex5.9: Asymptotes ═══════════════
def gen_ex5_9():
    s = next_style()
    fig, ax = plt.subplots(figsize=(8.5, 5.5))

    xL = np.linspace(-5.5, -0.06, 600)
    ax.plot(xL, 1/xL + np.log(1+np.exp(xL)), color=C(s,"curve"), lw=2.4, zorder=5)
    xR = np.linspace(0.06, 6.0, 600)
    ax.plot(xR, 1/xR + np.log(1+np.exp(xR)), color=C(s,"curve"), lw=2.4, zorder=5,
            label=r"$y=\frac{1}{x}+\ln(1+e^x)$")

    ax.axvline(x=0, color=C(s,"accent"), lw=1.8, ls=(0,(5,3)), alpha=0.85, zorder=4,
               label=r"铅直渐近线 $x=0$")
    xh = np.linspace(-5.8, -1.5, 100)
    ax.plot(xh, np.zeros_like(xh), "--", color=C(s,"accent"), lw=1.8, alpha=0.85, zorder=4,
            label=r"水平渐近线 $y=0$ ($x\to-\infty$)")
    xo = np.linspace(2.0, 6.2, 100)
    ax.plot(xo, xo, "--", color=C(s,"aux"), lw=1.8, alpha=0.85, zorder=4,
            label=r"斜渐近线 $y=x$ ($x\to+\infty$)")

    ax.annotate(r"$x=0$", xy=(0,-4.5), xytext=(1.3,-5.5), fontsize=10.5, fontweight="bold",
                color=C(s,"accent"), arrowprops=dict(arrowstyle="->",color=C(s,"accent"),lw=1.2,connectionstyle="arc3,rad=-0.2"),
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"accent"),alpha=0.90))
    ax.annotate(r"$y=0$ ($x\to-\infty$)", xy=(-4.5,0), xytext=(-3.5,0.8), fontsize=10.5,
                fontweight="bold", color=C(s,"accent"),
                arrowprops=dict(arrowstyle="->",color=C(s,"accent"),lw=1.2,connectionstyle="arc3,rad=0.2"),
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"accent"),alpha=0.90))
    ax.annotate(r"$y=x$ ($x\to+\infty$)", xy=(4.5,4.5), xytext=(3.5,6.2), fontsize=10.5,
                fontweight="bold", color=C(s,"aux"),
                arrowprops=dict(arrowstyle="->",color=C(s,"aux"),lw=1.2,connectionstyle="arc3,rad=-0.2"),
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"aux"),alpha=0.90))

    ax.set_xlim(-5.8,6.4); ax.set_ylim(-14,14)
    style_ax(ax, r"例 5.9  $y=\frac{1}{x}+\ln(1+e^x)$ 的三条渐近线")
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=9.5, edgecolor=LGRAY)

    fig.tight_layout()
    fig.savefig(SAVE + "ex5-9-asymptotes.png")
    plt.close(fig)
    print(f"  ex5.9 [{s['name']}]")


# ═══════════════ 5.6: y=(1-x^2)^3 ═══════════════
def gen_5_6():
    s = next_style()
    fig, ax = plt.subplots(figsize=(7.5, 5.0))

    x = np.linspace(-1.8, 1.8, 800)
    ax.plot(x, (1-x**2)**3, color=C(s,"curve"), lw=2.6, zorder=5, label=r"$y=(1-x^2)^3$")

    mark_point(ax, 0, 1, r"极大值 $(0,1)$", C(s,"accent"), offset=(25,-20))
    xip = 1/np.sqrt(5); yip = (1-xip**2)**3
    mark_point(ax, xip, yip, r"拐点 $(\frac{1}{\sqrt{5}},\frac{64}{125})$", C(s,"aux"), offset=(38,28))
    mark_point(ax, -xip, yip, r"拐点 $(-\frac{1}{\sqrt{5}},\frac{64}{125})$", C(s,"aux"), offset=(-80,28))

    ax.plot(1,0,"D",color=C(s,"emph"),ms=10,mec="white",mew=1.5,zorder=10)
    ax.plot(-1,0,"D",color=C(s,"emph"),ms=10,mec="white",mew=1.5,zorder=10)
    ax.annotate("$(1,0)$\n拐点", xy=(1,0), xytext=(28,-32), fontsize=10.5, fontweight="bold",
                color=C(s,"emph"), arrowprops=dict(arrowstyle="->",color=C(s,"emph"),lw=1.2,connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"emph"),alpha=0.90))
    ax.annotate("$(-1,0)$\n拐点", xy=(-1,0), xytext=(-68,-32), fontsize=10.5, fontweight="bold",
                color=C(s,"emph"), arrowprops=dict(arrowstyle="->",color=C(s,"emph"),lw=1.2,connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"emph"),alpha=0.90))

    ax.set_xlim(-1.95,1.95); ax.set_ylim(-1.0,1.35)
    style_ax(ax, r"图 5.6  $y=(1-x^2)^3$ 的图像 (偶函数)")
    ax.legend(loc="upper right", frameon=False, fontsize=10)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-6-poly-bell.png")
    plt.close(fig)
    print(f"  5.6 [{s['name']}]")


# ═══════════════ 5.8: y=x^x ═══════════════
def gen_5_8():
    s = next_style()
    fig, ax = plt.subplots(figsize=(7.5, 5.0))

    x = np.linspace(0.02, 3.5, 800)
    ax.plot(x, x**x, color=C(s,"curve"), lw=2.6, zorder=5, label=r"$y=x^x\;(x>0)$")

    ax.plot(0, 1, "o", color=C(s,"curve"), ms=10, mfc="white", mec=C(s,"curve"), mew=2.2, zorder=9)
    ax.annotate(r"$\lim_{x\to0^+}x^x=1$", xy=(0,1), xytext=(60,5), fontsize=10.5,
                color=C(s,"curve"),
                arrowprops=dict(arrowstyle="->",color=C(s,"curve"),lw=1.2,connectionstyle="arc3,rad=0.25"),
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"curve"),alpha=0.90))

    xe = 1/np.e
    mark_point(ax, xe, xe**xe, r"极小值 $(\frac{1}{e},\,e^{-1/e})$", C(s,"accent"), offset=(40,-24))

    ax.annotate(r"恒有 $y''>0$，处处凹", xy=(2.2, 8), fontsize=10.5, color=GRAY,
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=GRAY,alpha=0.85))

    ax.set_xlim(-0.2,3.7); ax.set_ylim(0.3,12)
    style_ax(ax, r"图 5.8  $y=x^x\;(x>0)$ 的图像")
    ax.legend(loc="upper left", frameon=False, fontsize=10)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-8-x-to-x.png")
    plt.close(fig)
    print(f"  5.8 [{s['name']}]")


# ═══════════════ 5.9: y=e^x/x ═══════════════
def gen_5_9():
    s = next_style()
    fig, ax = plt.subplots(figsize=(8, 5.2))

    xL = np.linspace(-4.0, -0.08, 600); xR = np.linspace(0.08, 4.5, 600)
    ax.plot(xL, np.exp(xL)/xL, color=C(s,"curve"), lw=2.4, zorder=5)
    ax.plot(xR, np.exp(xR)/xR, color=C(s,"curve"), lw=2.4, zorder=5, label=r"$y=\frac{e^x}{x}$")

    ax.axvline(x=0, color=C(s,"accent"), lw=1.8, ls=(0,(5,3)), alpha=0.85, zorder=4,
               label=r"铅直渐近线 $x=0$")
    xh = np.linspace(-4.2,-1.5,100)
    ax.plot(xh, np.zeros_like(xh), "--", color=C(s,"aux"), lw=1.8, alpha=0.85, zorder=4,
            label=r"水平渐近线 $y=0$ ($x\to-\infty$)")

    mark_point(ax, 1, np.e, r"极小值 $(1,\,e)$", C(s,"accent"), offset=(42,-22))

    ax.annotate(r"$x<0$: $y''<0$ 凸", xy=(-2.8, -0.4), fontsize=10.5, color=C(s,"aux"),
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"aux"),alpha=0.90))
    ax.annotate(r"$x>0$: $y''>0$ 凹", xy=(2.5, 5.5), fontsize=10.5, color=C(s,"curve"),
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"curve"),alpha=0.90))

    ax.set_xlim(-4.3,4.8); ax.set_ylim(-15,17)
    style_ax(ax, r"图 5.9  $y=\frac{e^x}{x}$ 的图像")
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=9.5, edgecolor=LGRAY)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-9-ex-over-x.png")
    plt.close(fig)
    print(f"  5.9 [{s['name']}]")


# ═══════════════ 5.10: r=sin²θ Cartesian ═══════════════
def gen_5_10():
    s = next_style()
    fig, ax = plt.subplots(figsize=(7.5, 4.8))

    th = np.linspace(0, np.pi, 600)
    ax.plot(th, np.sin(th)**2, color=C(s,"curve"), lw=2.6, zorder=5, label=r"$r=\sin^2\theta$")

    mark_point(ax, np.pi/2, 1, r"极大值 $(\frac{\pi}{2},1)$", C(s,"accent"), offset=(32,-24))
    mark_point(ax, np.pi/4, 0.5, r"拐点 $(\frac{\pi}{4},\frac{1}{2})$", C(s,"aux"), offset=(38,30))
    mark_point(ax, 3*np.pi/4, 0.5, r"拐点 $(\frac{3\pi}{4},\frac{1}{2})$", C(s,"aux"), offset=(-90,30))

    ax.set_xticks([0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi])
    ax.set_xticklabels(["0", r"$\frac{\pi}{4}$", r"$\frac{\pi}{2}$", r"$\frac{3\pi}{4}$", r"$\pi$"])
    ax.set_xlim(-0.1, np.pi+0.1); ax.set_ylim(-0.05, 1.18)
    style_ax(ax, r"图 5.10  $r=\sin^2\theta$ 的直角坐标图像", xl=r"$\theta$", yl=r"$r$")
    ax.legend(loc="upper right", frameon=False, fontsize=10)

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-10-sin2theta-cartesian.png")
    plt.close(fig)
    print(f"  5.10 [{s['name']}]")


# ═══════════════ 5.11: r=sin²θ Polar ═══════════════
def gen_5_11():
    s = next_style()
    fig, ax = plt.subplots(figsize=(6.5, 6.5), subplot_kw={'projection': 'polar'})

    th = np.linspace(0, np.pi, 500)
    r = np.sin(th)**2
    ax.plot(th, r, color=C(s,"curve"), lw=2.6, zorder=5, label=r"$r=\sin^2\theta$")
    ax.fill(th, r, alpha=0.15, color=C(s,"curve"))

    ax.plot(0, 0, "o", color=C(s,"accent"), ms=10, zorder=10)
    ax.plot(np.pi/2, 1, "o", color=C(s,"accent"), ms=10, zorder=10)
    ax.annotate(r"$(\frac{\pi}{2},1)$", xy=(np.pi/2,1), xytext=(22,20),
                textcoords="offset points", fontsize=11, fontweight="bold", color=C(s,"accent"),
                arrowprops=dict(arrowstyle="->",color=C(s,"accent"),lw=1.2,connectionstyle="arc3,rad=0.3"),
                bbox=dict(boxstyle="round,pad=0.3",fc="white",ec=C(s,"accent"),alpha=0.92))

    ax.set_title(r"图 5.11  $r=\sin^2\theta$ 的极坐标图像", fontweight="bold", pad=18, fontsize=15)
    ax.set_rlim(0, 1.15)
    ax.grid(True, ls=":", alpha=0.3)
    ax.legend(loc="upper right", frameon=False, fontsize=10, bbox_to_anchor=(1.35,1.1))

    fig.tight_layout()
    fig.savefig(SAVE + "fig5-11-sin2theta-polar.png")
    plt.close(fig)
    print(f"  5.11 [{s['name']}]")


# ═══════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    reset_cycle()
    print("Regenerating all figures (v4 clean color schemes)...")
    gen_5_2()
    gen_5_3()
    gen_5_4()
    gen_5_5()
    gen_ex5_9()
    gen_5_6()
    gen_5_8()
    gen_5_9()
    gen_5_10()
    gen_5_11()
    print("Done — all figures regenerated.")
