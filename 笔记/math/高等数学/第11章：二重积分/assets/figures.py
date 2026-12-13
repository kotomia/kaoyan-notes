"""
二重积分全套插图 — Manim Community v0.21+
渲染：manim -ql figures.py --format png
输出：同目录下 media/images/figures/
"""

from manim import *
import numpy as np

config.background_color = WHITE
config.tex_template = TexTemplate()
config.tex_template.add_to_preamble(r"\usepackage{amsmath,amssymb}")
config.tex_template.add_to_preamble(r"\usepackage{ctex}")
config.tex_compiler = "xelatex"

DARK = "#2C3E50"
ACCENT = "#E74C3C"
BLUE = "#3498DB"
GREEN = "#27AE60"
ORANGE = "#E67E22"
PURPLE = "#9B59B6"
GRAY = "#BDC3C7"
LIGHT_GRAY = "#ECF0F1"


def setup_axes(x_min=-1, x_max=5, y_min=-1, y_max=4):
    axes = Axes(
        x_range=[x_min, x_max, 1],
        y_range=[y_min, y_max, 1],
        x_length=x_max - x_min,
        y_length=y_max - y_min,
        axis_config={"color": DARK, "stroke_width": 2, "include_ticks": False},
    )
    return axes


# ============================================================
# 篇1：概念与性质
# ============================================================

class Fig01_CurvedTopCylinder(ThreeDScene):
    """曲顶柱体：区域 D 上的曲顶柱体体积 = 二重积分几何意义"""
    def construct(self):
        self.set_camera_orientation(phi=60 * DEGREES, theta=-65 * DEGREES, zoom=0.8)

        # 底面区域 D（单位正方形变形）
        n = 6
        grid = VGroup()
        for i in range(n):
            for j in range(n):
                x, y = i * 0.4, j * 0.4
                top_z = 1.2 + 0.3 * np.sin(x) + 0.2 * np.cos(y)
                cell = Prism(
                    dimensions=[0.4, 0.4, top_z],
                    fill_opacity=0.6,
                    fill_color=BLUE if (i + j) % 2 == 0 else GREEN,
                    stroke_color=DARK,
                    stroke_width=1,
                )
                cell.move_to([x + 0.2, y + 0.2, top_z / 2])
                grid.add(cell)
        grid.shift(RIGHT * 0.5 + OUT * 0.5)
        self.add(grid)

        # 说明文字
        title = Text("曲顶柱体体积", font_size=30, color=DARK).to_corner(UL)
        formula = MathTex(r"V=\iint_D f(x,y)\,d\sigma", color=DARK, font_size=36).next_to(title, DOWN, buff=0.3)
        self.add_fixed_in_frame_mobjects(title, formula)
        self.remove(title, formula)
        self.add_fixed_in_frame_mobjects(title, formula)


class Fig02_AxisSymmetry(Scene):
    """普通对称性：关于 x 轴 / y 轴对称，奇零偶倍"""
    def construct(self):
        axes = Axes(
            x_range=[-3.5, 3.5, 1],
            y_range=[-2.5, 2.5, 1],
            x_length=7,
            y_length=5,
            axis_config={"color": DARK, "stroke_width": 2},
        )
        self.add(axes)

        # 关于y轴对称的区域（上半）
        def upper_bound(x):
            return np.sqrt(4 - x ** 2 / 3) + 0.3 * np.sin(2 * x) / 2

        # 上半正侧
        upper = axes.plot(lambda x: upper_bound(x), x_range=[-2.5, 2.5], color=BLUE, stroke_width=2)
        # 下半对称侧
        lower = axes.plot(lambda x: -upper_bound(x), x_range=[-2.5, 2.5], color=BLUE, stroke_width=1, stroke_opacity=0.4)

        # 填充上半
        area_top = axes.get_area(upper, x_range=[-2.5, 2.5], color=BLUE, opacity=0.15)
        area_bottom = axes.get_area(lower, x_range=[-2.5, 2.5], color=RED, opacity=0.15)

        # 对称点
        dot_upper = Dot(axes.c2p(1.2, upper_bound(1.2)), color=ACCENT, z_index=10)
        dot_lower = Dot(axes.c2p(1.2, -upper_bound(1.2)), color=ORANGE, z_index=10)
        dashed = DashedLine(dot_upper, dot_lower, color=GRAY)

        label_top = MathTex(r"f(x,y)", color=ACCENT, font_size=20).next_to(dot_upper, UR, buff=0.05)
        label_bot = MathTex(r"-f(x,y)", color=ORANGE, font_size=20).next_to(dot_lower, DR, buff=0.05)

        self.add(area_top, area_bottom, upper, lower, dashed, dot_upper, dot_lower, label_top, label_bot)

        # 结论框
        box = SurroundingRectangle(
            VGroup(
                Text("D 关于 x 轴对称", color=DARK, font_size=24),
                MathTex(r"f(x,y)=f(x,-y)\Rightarrow 2\iint_{D_+}f", color=BLUE, font_size=22),
                MathTex(r"f(x,y)=-f(x,-y)\Rightarrow 0", color=ACCENT, font_size=22),
            ).arrange(DOWN, buff=0.2),
            buff=0.2,
            color=GRAY,
            fill_color=LIGHT_GRAY,
            fill_opacity=0.5,
        )
        box.to_edge(UP, buff=0.3)
        text = VGroup(
            Text("D 关于 x 轴对称", color=DARK, font_size=24),
            MathTex(r"f(x,y)=f(x,-y)\Rightarrow 2\iint_{D_+}f", color=BLUE, font_size=22),
            MathTex(r"f(x,y)=-f(x,-y)\Rightarrow 0", color=ACCENT, font_size=22),
        ).arrange(DOWN, buff=0.2).move_to(box)
        self.add(box, text)


class Fig03_RotationSymmetry(Scene):
    """轮换对称性：D 关于 y=x 对称"""
    def construct(self):
        axes = Axes(
            x_range=[0, 4.5, 1],
            y_range=[0, 4.5, 1],
            x_length=5,
            y_length=5,
            axis_config={"color": DARK, "stroke_width": 2},
        )
        self.add(axes)

        # y=x 直线
        line_yx = axes.plot(lambda x: x, x_range=[0, 4], color=GRAY, stroke_width=1.5)
        self.add(line_yx)

        # 区域 D（第一象限内某对称图形）
        def boundary(x):
            return 2.5 + 0.4 * np.cos(x * 1.2) + 0.3 * np.sin(x / 2)

        curve_upper = axes.plot(lambda x: boundary(x), x_range=[0.5, 3.5], color=BLUE, stroke_width=2)
        curve_lower = axes.plot(lambda x: np.sqrt(4 - (x - 2) ** 2) + 1.5 if abs(x - 2) < 2 else 1.5,
                                x_range=[0.5, 3.5], color=BLUE, stroke_width=0)  # 下部用镜像点表示
        # 其实简化：画一个区域并标对称点
        # 用椭圆区域近似
        ellipse = Ellipse(width=3, height=2, color=BLUE, fill_opacity=0.15, fill_color=BLUE, stroke_width=2)
        ellipse.rotate(45 * DEGREES)
        ellipse.move_to(axes.c2p(2, 2))
        self.add(ellipse)

        # 两个对称点
        p1 = axes.c2p(1.2, 2.8)
        p2 = axes.c2p(2.8, 1.2)
        dot_a = Dot(p1, color=ACCENT, z_index=10)
        dot_b = Dot(p2, color=ORANGE, z_index=10)
        self.add(dot_a, dot_b)

        lab_a = MathTex(r"(x,y)", color=ACCENT, font_size=20).next_to(dot_a, UL, buff=0.05)
        lab_b = MathTex(r"(y,x)", color=ORANGE, font_size=20).next_to(dot_b, DR, buff=0.05)
        self.add(lab_a, lab_b)

        # 标注 y=x
        label_yx = MathTex(r"y=x", color=GRAY, font_size=20).next_to(axes.c2p(3.2, 3.2), UR, buff=0.05)
        self.add(label_yx)

        # 结论
        text = VGroup(
            Text("D 关于 y=x 对称", color=DARK, font_size=24),
            MathTex(r"\iint_D f(x,y)=\iint_D f(y,x)", color=BLUE, font_size=22),
            MathTex(r"=\frac12\iint_D\bigl[f(x,y)+f(y,x)\bigr]", color=ACCENT, font_size=22),
        ).arrange(DOWN, buff=0.2).to_corner(UR, buff=0.3)
        box = SurroundingRectangle(text, buff=0.2, color=GRAY, fill_color=LIGHT_GRAY, fill_opacity=0.5)
        self.add(box, text)


class Fig04_ComparisonFourRegions(Scene):
    """例3：四个区域 D1~D4 与 2x²+y²=2 的位置关系"""
    def construct(self):
        axes = Axes(
            x_range=[-2.5, 2.5, 1],
            y_range=[-2, 2, 1],
            x_length=6,
            y_length=4.5,
            axis_config={"color": DARK, "stroke_width": 2},
        )
        self.add(axes)

        # D1: 单位圆
        d1 = Circle(radius=1, color=BLUE, stroke_width=2).move_to(axes.c2p(0, 0))
        self.add(d1)

        # D2: 半径 sqrt2 圆
        d2 = Circle(radius=np.sqrt(2), color=ORANGE, stroke_width=2, stroke_opacity=0.7).move_to(axes.c2p(0, 0))
        self.add(d2)

        # D3: x²+2y²=2 椭圆 (水平方向大)
        d3 = Ellipse(width=np.sqrt(2) * 2, height=2, color=GREEN, stroke_width=2).move_to(axes.c2p(0, 0))
        self.add(d3)

        # D4: 2x²+y²=2 即 x² + y²/2 = 1，x 半轴 1, y 半轴 √2
        d4 = Ellipse(width=2 * 1, height=2 * np.sqrt(2), color=PURPLE, stroke_width=2).move_to(axes.c2p(0, 0))
        self.add(d4)

        labels = VGroup(
            MathTex(r"D_1", color=BLUE, font_size=22).move_to(axes.c2p(0.8, 0.7)),
            MathTex(r"D_2", color=ORANGE, font_size=22).move_to(axes.c2p(1.2, 1.1)),
            MathTex(r"D_3", color=GREEN, font_size=22).move_to(axes.c2p(1.5, 0.5)),
            MathTex(r"D_4", color=PURPLE, font_size=22).move_to(axes.c2p(0.5, 1.3)),
        )
        self.add(labels)

        title = Text("被积函数 f = 1 - x² - y²/2 的零曲线即 D4 边界",
                     font_size=20, color=DARK).to_edge(DOWN, buff=0.2)
        self.add(title)


class Fig05_MeanValueTheorem(Scene):
    """二重积分中值定理 + 估值不等式"""
    def construct(self):
        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 4.5, 1],
            x_length=6,
            y_length=4,
            axis_config={"color": DARK, "stroke_width": 2},
        )
        self.add(axes)

        # 区域 D：矩形
        rect = Rectangle(width=4, height=2, fill_opacity=0.15, fill_color=BLUE,
                        stroke_color=DARK, stroke_width=2).move_to(axes.c2p(3, 1.2))
        self.add(rect)

        # 最大值最小值线
        m_line = axes.get_horizontal_line(axes.c2p(3, 0.8), color=GREEN, stroke_width=2)
        M_line = axes.get_horizontal_line(axes.c2p(3, 2.5), color=ACCENT, stroke_width=2)
        self.add(m_line, M_line)

        # 某个高度代表中值
        xi_line = DashedLine(axes.c2p(1, 1.6), axes.c2p(5, 1.6), color=ORANGE, stroke_width=2)
        self.add(xi_line)

        # 标注
        labels = VGroup(
            MathTex(r"m", color=GREEN, font_size=24).next_to(axes.c2p(5, 0.8), RIGHT, buff=0.1),
            MathTex(r"M", color=ACCENT, font_size=24).next_to(axes.c2p(5, 2.5), RIGHT, buff=0.1),
            MathTex(r"f(\xi,\eta)", color=ORANGE, font_size=24).next_to(axes.c2p(5, 1.6), RIGHT, buff=0.1),
        )
        self.add(labels)

        formula = MathTex(
            r"m\cdot A \le \iint_D f(x,y)\,d\sigma \le M\cdot A",
            color=DARK, font_size=26,
        ).to_edge(UP, buff=0.3)
        formula2 = MathTex(
            r"\iint_D f = f(\xi,\eta)\cdot A\quad(\exists(\xi,\eta)\in D)",
            color=ORANGE, font_size=24,
        ).next_to(formula, DOWN, buff=0.3)
        self.add(formula, formula2)


# ============================================================
# 篇2：计算
# ============================================================

class Fig06_XTypeYType(Scene):
    """X 型区域 vs Y 型区域"""
    def construct(self):
        axes1 = Axes(
            x_range=[0, 4.5, 1], y_range=[0, 3.5, 1],
            x_length=4, y_length=3.2,
            axis_config={"color": DARK, "stroke_width": 2},
        ).shift(LEFT * 3)

        axes2 = Axes(
            x_range=[0, 4.5, 1], y_range=[0, 3.5, 1],
            x_length=4, y_length=3.2,
            axis_config={"color": DARK, "stroke_width": 2},
        ).shift(RIGHT * 3)

        self.add(axes1, axes2)

        # X型：上下曲线
        def y1(x): return 0.3 + 0.4 * x
        def y2(x): return 3 - 0.25 * (x - 1.5) ** 2

        upper1 = axes1.plot(y2, x_range=[0.5, 4], color=BLUE, stroke_width=2)
        lower1 = axes1.plot(y1, x_range=[0.5, 4], color=ACCENT, stroke_width=2)
        area1 = axes1.get_area(upper1, [0.5, 4], color=BLUE, opacity=0.15, bounded_graph=lower1)

        # 箭头：先 y 后 x
        arrow1 = DoubleArrow(
            axes1.c2p(2.5, y1(2.5)), axes1.c2p(2.5, y2(2.5)),
            color=GREEN, stroke_width=3, tip_length=0.15,
        )
        arrow_x1 = Arrow(
            axes1.c2p(0.5, 0.1), axes1.c2p(4, 0.1),
            color=DARK, stroke_width=3, buff=0,
        )

        label_x = Text("X 型", font_size=24, color=DARK).next_to(axes1, UP, buff=0.2)
        self.add(area1, upper1, lower1, arrow1, arrow_x1, label_x)

        # Y型：左右曲线 (y 为自变量，用参数曲线)
        def x_left(y): return 0.5 + 0.5 * y
        def x_right(y): return 4 - 0.3 * (y - 1.5) ** 2

        left = axes2.plot_parametric_curve(lambda t: (x_left(t), t), t_range=[0.5, 3], color=ACCENT, stroke_width=2)
        right = axes2.plot_parametric_curve(lambda t: (x_right(t), t), t_range=[0.5, 3], color=BLUE, stroke_width=2)

        # 填充 Y 型区域（多边形近似）
        poly_pts = []
        for y in np.linspace(0.5, 3, 40):
            poly_pts.append(axes2.c2p(x_left(y), y))
        for y in np.linspace(3, 0.5, 40):
            poly_pts.append(axes2.c2p(x_right(y), y))
        poly = Polygon(*poly_pts, fill_color=BLUE, fill_opacity=0.15,
                       stroke_color=BLUE, stroke_width=0)
        self.add(poly, left, right)

        arrow2 = DoubleArrow(
            axes2.c2p(x_left(2), 2), axes2.c2p(x_right(2), 2),
            color=GREEN, stroke_width=3, tip_length=0.15,
        )
        arrow_y2 = Arrow(
            axes2.c2p(0.1, 0.5), axes2.c2p(0.1, 3),
            color=DARK, stroke_width=3, buff=0,
        )
        label_y = Text("Y 型", font_size=24, color=DARK).next_to(axes2, UP, buff=0.2)
        self.add(arrow2, arrow_y2, label_y)


class Fig07_PolarThreeCases(Scene):
    """极坐标三种情形：极点在区域外 / 边界上 / 内部"""
    def construct(self):
        def cross(origin, title):
            # 以极点为原点的坐标十字
            cr = VGroup(
                Line(origin + LEFT * 0.4, origin + RIGHT * 0.4, color=GRAY, stroke_width=1.2),
                Line(origin + DOWN * 0.4, origin + UP * 0.4, color=GRAY, stroke_width=1.2),
            )
            pole = Dot(origin, color=ACCENT, radius=0.08)
            lab = Text(title, font_size=22, color=DARK).next_to(origin, DOWN, buff=1.6)
            return cr, pole, lab

        def rad_ray(origin, ang_deg, R, color=ACCENT):
            a = np.radians(ang_deg)
            return DashedLine(origin, origin + np.array([R * np.cos(a), R * np.sin(a), 0]),
                              color=color, stroke_width=1.5)

        # —— 情形 1：极点在 D 外（环形带，不触及极点）——
        o1 = LEFT * 4.2
        c1, p1, l1 = cross(o1, "极点在 D 外")
        r_in, r_out = 1.0, 1.9
        band = AnnularSector(inner_radius=r_in, outer_radius=r_out,
                             start_angle=np.radians(35), angle=np.radians(95),
                             fill_color=BLUE, fill_opacity=0.4,
                             stroke_color=DARK, stroke_width=1.5).shift(o1)
        ray1a = rad_ray(o1, 35, r_out)
        ray1b = rad_ray(o1, 130, r_out)

        # —— 情形 2：极点在边界上（扇形，顶点即极点）——
        o2 = RIGHT * 0.1
        c2, p2, l2 = cross(o2, "极点在边界上")
        sector2 = Sector(radius=1.9, start_angle=0, angle=np.radians(110),
                         fill_color=BLUE, fill_opacity=0.45,
                         stroke_color=DARK, stroke_width=1.5).shift(o2)
        ray2a = rad_ray(o2, 0, 1.9)
        ray2b = rad_ray(o2, 110, 1.9)
        # 极点恰在扇形顶点（边界上）

        # —— 情形 3：极点在 D 内（整圆）——
        o3 = RIGHT * 4.5
        c3, p3, l3 = cross(o3, "极点在 D 内")
        disk3 = Circle(radius=1.9, color=DARK, stroke_width=1.5,
                       fill_color=BLUE, fill_opacity=0.4).move_to(o3)
        ray3a = rad_ray(o3, 0, 1.9, DARK)

        self.add(
            band, ray1a, ray1b, c1, p1, l1,
            sector2, ray2a, ray2b, c2, p2, l2,
            disk3, ray3a, c3, p3, l3,
        )


class Fig08_SwapOrderRegion(Scene):
    """交换积分次序：区域 D 由 π/2 ≤ x ≤ π, sinx ≤ y ≤ 1 确定"""
    def construct(self):
        axes = Axes(
            x_range=[0, 4, np.pi / 2],
            y_range=[0, 1.5, 0.5],
            x_length=6,
            y_length=3.5,
            axis_config={"color": DARK, "stroke_width": 2, "include_ticks": False},
        )
        self.add(axes)

        # y = sinx, x from π/2 to π
        curve = axes.plot(lambda x: np.sin(x), x_range=[np.pi / 2, np.pi],
                          color=BLUE, stroke_width=2.5)
        # y = 1
        top_line = axes.plot(lambda x: 1, x_range=[np.pi / 2, np.pi],
                             color=ACCENT, stroke_width=2)
        # 左右边界
        left = DashedLine(axes.c2p(np.pi / 2, 0), axes.c2p(np.pi / 2, 1), color=GRAY)
        right = DashedLine(axes.c2p(np.pi, 0), axes.c2p(np.pi, 1), color=GRAY)

        # 区域填充
        x_vals = np.linspace(np.pi / 2, np.pi, 50)
        pts = []
        for x in x_vals:
            pts.append(axes.c2p(x, np.sin(x)))
        for x in reversed(x_vals):
            pts.append(axes.c2p(x, 1))
        poly = Polygon(*pts, fill_color=BLUE, fill_opacity=0.2,
                       stroke_color=DARK, stroke_width=0)

        self.add(poly, curve, top_line, left, right)

        label = MathTex(
            r"D:\ \frac{\pi}{2}\le x\le \pi,\ \sin x\le y\le 1",
            color=DARK, font_size=26,
        ).to_edge(UP, buff=0.3)
        self.add(label)


class Fig09_ArcSinRegion(Scene):
    """例3 区域 D：0 ≤ y ≤ 1, y ≤ x ≤ 1"""
    def construct(self):
        axes = Axes(
            x_range=[0, 1.5, 0.5], y_range=[0, 1.5, 0.5],
            x_length=5, y_length=5,
            axis_config={"color": DARK, "stroke_width": 2},
        )
        self.add(axes)

        # y = x
        line_yx = axes.plot(lambda x: x, x_range=[0, 1], color=BLUE, stroke_width=2)
        # x = 1
        right = DashedLine(axes.c2p(1, 0), axes.c2p(1, 1), color=GRAY)
        # y = 1
        top = DashedLine(axes.c2p(0, 1), axes.c2p(1, 1), color=GRAY)

        # 三角形区域
        tri = Polygon(
            axes.c2p(0, 0), axes.c2p(1, 0), axes.c2p(1, 1),
            fill_color=BLUE, fill_opacity=0.2, stroke_color=DARK, stroke_width=0,
        )
        self.add(tri, line_yx, right, top)

        labels = VGroup(
            MathTex(r"y=x", color=BLUE, font_size=22).move_to(axes.c2p(0.6, 0.7)),
            MathTex(r"D: 0\le y\le 1,\ y\le x\le 1", color=DARK, font_size=22),
        )
        labels.arrange(DOWN, buff=0.3).to_corner(UR, buff=0.3)
        self.add(labels)


class Fig10_PolarAnnulus(Scene):
    """极坐标：第一象限圆环区域（例4/例5/例6）"""
    def construct(self):
        axes = PolarPlane(
            azimuth_units="degrees",
            size=4.5,
            radius_max=3,
            azimuth_step=30,
            radius_step=1,
            background_line_style={"stroke_color": GRAY, "stroke_opacity": 0.4},
        )
        self.add(axes)

        # 第一象限扇形圆环
        sector = AnnularSector(
            inner_radius=0.8, outer_radius=2.5,
            angle=90, start_angle=0,
            fill_color=BLUE, fill_opacity=0.3,
            stroke_color=DARK, stroke_width=1.5,
        )
        self.add(sector)

        label = MathTex(
            r"\frac14\le u^2+v^2\le x^2,\ u>0,\ v>0",
            color=DARK, font_size=24,
        ).to_edge(UP, buff=0.3)
        self.add(label)


class Fig11_GaussianFirstQuadrant(ThreeDScene):
    """高斯积分：第一象限的 e^{-(x²+y²)} 曲面"""
    def construct(self):
        self.set_camera_orientation(phi=55 * DEGREES, theta=-50 * DEGREES, zoom=0.7)

        # x,y ≥ 0 的曲面
        surf = Surface(
            lambda u, v: np.array([u, v, np.exp(-(u ** 2 + v ** 2))]),
            u_range=[0, 2.5], v_range=[0, 2.5],
            fill_opacity=0.8, fill_color=BLUE,
            stroke_color=DARK, stroke_width=0.3,
        )
        self.add(surf)

        title = Text("高斯积分 I²：第一象限曲面下体积",
                     font_size=28, color=DARK).to_corner(UL)
        formula = MathTex(r"I^2=\iint_{\mathbb{R}_+^2}e^{-(x^2+y^2)}dxdy",
                          color=DARK, font_size=30).next_to(title, DOWN, buff=0.3)
        self.add_fixed_in_frame_mobjects(title, formula)


class Fig12_JacobianIntuition(Scene):
    """雅可比行列式：面积微元变换示意"""
    def construct(self):
        # 左：uv 平面
        axes_uv = Axes(
            x_range=[0, 3, 1], y_range=[0, 3, 1],
            x_length=3, y_length=3,
            axis_config={"color": DARK, "stroke_width": 2},
        ).shift(LEFT * 4)
        axes_uv_labels = VGroup(
            MathTex(r"u", color=DARK, font_size=22).next_to(axes_uv.get_x_axis(), RIGHT),
            MathTex(r"v", color=DARK, font_size=22).next_to(axes_uv.get_y_axis(), UP),
            Text("uv 平面", font_size=20, color=DARK).next_to(axes_uv, DOWN, buff=0.2),
        )

        # uv 小矩形
        rect_uv = Rectangle(width=0.6, height=0.8, fill_color=BLUE, fill_opacity=0.4,
                            stroke_color=DARK, stroke_width=2)
        rect_uv.move_to(axes_uv.c2p(1.5, 1.5))
        self.add(axes_uv, axes_uv_labels, rect_uv)

        # 箭头
        arrow = Arrow(LEFT * 2, RIGHT * 2, color=DARK, stroke_width=3, buff=0.2).shift(UP * 1.5)
        lab_arr = MathTex(r"x=x(u,v)\atop y=y(u,v)", color=DARK, font_size=22).next_to(arrow, UP, buff=0.1)
        lab_j = MathTex(r"dA=|J|\,du\,dv", color=ACCENT, font_size=24).next_to(arrow, DOWN, buff=0.1)
        self.add(arrow, lab_arr, lab_j)

        # 右：xy 平面（经仿射变换后的小平行四边形）
        axes_xy = Axes(
            x_range=[0, 3, 1], y_range=[0, 3, 1],
            x_length=3, y_length=3,
            axis_config={"color": DARK, "stroke_width": 2},
        ).shift(RIGHT * 4)
        axes_xy_labels = VGroup(
            MathTex(r"x", color=DARK, font_size=22).next_to(axes_xy.get_x_axis(), RIGHT),
            MathTex(r"y", color=DARK, font_size=22).next_to(axes_xy.get_y_axis(), UP),
            Text("xy 平面", font_size=20, color=DARK).next_to(axes_xy, DOWN, buff=0.2),
        )

        # 变换后的平行四边形（模拟雅可比）
        parallelogram = Polygon(
            axes_xy.c2p(1.2, 1.2),
            axes_xy.c2p(2.2, 1.4),
            axes_xy.c2p(2.5, 2.6),
            axes_xy.c2p(1.5, 2.4),
            fill_color=GREEN, fill_opacity=0.4,
            stroke_color=DARK, stroke_width=2,
        )
        self.add(axes_xy, axes_xy_labels, parallelogram)


class Fig13_QuarterCircle(Scene):
    """例10 区域：第一象限 1/4 圆"""
    def construct(self):
        axes = Axes(
            x_range=[0, 1.5, 0.5], y_range=[0, 1.5, 0.5],
            x_length=5, y_length=5,
            axis_config={"color": DARK, "stroke_width": 2},
        )
        self.add(axes)

        # 第一象限 1/4 圆，半径对应坐标尺度（用多边形采样，精确贴合坐标轴）
        quarter_pts = [axes.c2p(0, 0)]
        for th in np.linspace(0, np.pi / 2, 40):
            quarter_pts.append(axes.c2p(np.cos(th), np.sin(th)))
        quarter = Polygon(*quarter_pts, fill_color=BLUE, fill_opacity=0.3,
                          stroke_color=DARK, stroke_width=2.5)
        self.add(quarter)

        label = MathTex(r"D:\ 0\le x\le1,\ 0\le y\le\sqrt{1-x^2}",
                       color=DARK, font_size=24).to_edge(UP, buff=0.3)
        self.add(label)


class Fig14_TriangleSubstitution(Scene):
    """例11 区域：x≥0, y≥0, x+y≤1 三角形"""
    def construct(self):
        axes = Axes(
            x_range=[0, 1.5, 0.5], y_range=[0, 1.5, 0.5],
            x_length=5, y_length=5,
            axis_config={"color": DARK, "stroke_width": 2},
        )
        self.add(axes)

        # x+y=1 直线
        line = axes.plot(lambda x: 1 - x, x_range=[0, 1], color=BLUE, stroke_width=2.5)

        # 三角形
        tri = Polygon(
            axes.c2p(0, 0), axes.c2p(1, 0), axes.c2p(0, 1),
            fill_color=BLUE, fill_opacity=0.2, stroke_color=DARK, stroke_width=0,
        )
        self.add(tri, line)

        label = MathTex(r"D:\ x\ge0,\ y\ge0,\ x+y\le1",
                        color=DARK, font_size=24).to_edge(UP, buff=0.3)
        self.add(label)


# ============================================================
# 篇3：古鲁金
# ============================================================

class Fig15_PappusPrinciple(Scene):
    """古鲁金第二定理：平面区域绕不相交轴旋转，V = 2π·S·r(形心)"""
    def construct(self):
        # 左侧：平面区域 + 形心 + 轴
        axes = Axes(
            x_range=[0, 4, 1], y_range=[-1, 3, 1],
            x_length=5, y_length=4,
            axis_config={"color": DARK, "stroke_width": 2},
        ).shift(LEFT * 3.5)
        self.add(axes)

        # 区域 D（上半圆 + 矩形组合）
        semicircle = Arc(radius=1, start_angle=0, angle=180, color=BLUE, stroke_width=2).shift(axes.c2p(2, 0.5))
        rect = Rectangle(width=2, height=0.5, fill_color=BLUE, fill_opacity=0.3,
                         stroke_color=BLUE, stroke_width=2).move_to(axes.c2p(2, 0.25))
        # 半圆填充
        semi_area = Sector(radius=1, start_angle=0, angle=180,
                          fill_color=BLUE, fill_opacity=0.3, stroke_width=0).move_to(axes.c2p(2, 0.5))
        self.add(rect, semi_area, semicircle)

        # 旋转轴 y = -x （用虚线）
        rot_axis = DashedLine(axes.c2p(0.5, 0.5), axes.c2p(3, -0.5),
                             color=ACCENT, stroke_width=2)
        lab_axis = MathTex(r"L: x+y=0", color=ACCENT, font_size=22).next_to(axes.c2p(3, -0.5), DR, buff=0.05)
        self.add(rot_axis, lab_axis)

        # 形心
        centroid = Dot(axes.c2p(2, 0.9), color=ORANGE, z_index=10)
        lab_c = Dot(axes.c2p(2, 0.9), color=ORANGE, z_index=10)
        lab_ct = MathTex(r"(\bar x,\bar y)", color=ORANGE, font_size=22).next_to(lab_c, UP, buff=0.05)
        self.add(centroid, lab_ct)

        # 右侧：旋转体示意（2D 环形 + 转轴符号）
        ring = Annulus(inner_radius=0.55, outer_radius=1.05,
                       fill_color=BLUE, fill_opacity=0.5,
                       stroke_color=DARK, stroke_width=1.5)
        ring.shift(RIGHT * 3.5 + DOWN * 0.2)
        # 画几条旋转弧表示三维
        arc1 = Arc(radius=1.05, angle=TAU, color=DARK, stroke_width=1)
        arc1.shift(RIGHT * 3.5 + DOWN * 0.2)
        self.add(ring, arc1)

        lab_torus = Text("旋转体", font_size=22, color=DARK).next_to(ring, UP, buff=0.2)
        self.add(lab_torus)

        formula = MathTex(r"V = 2\pi S \cdot r(\bar x,\bar y)",
                          color=DARK, font_size=28).to_edge(DOWN, buff=0.3)
        self.add(formula)


class Fig16_CompositeCentroid(Scene):
    """例2：两个半圆组成的第一象限组合区域形心"""
    def construct(self):
        axes = Axes(
            x_range=[0, 4.5, 1], y_range=[0, 3, 1],
            x_length=5.5, y_length=3.5,
            axis_config={"color": DARK, "stroke_width": 2},
        )
        self.add(axes)

        # 大圆 R=2，右切 y 轴，上半圆，中心 (2, 0)
        big = Sector(radius=2, start_angle=0, angle=180,
                    fill_color=BLUE, fill_opacity=0.25,
                    stroke_color=DARK, stroke_width=0)
        big.shift(axes.c2p(2, 0))

        # 小圆 r=1，右切 y 轴，上半圆，中心 (1, 0)
        small = Sector(radius=1, start_angle=0, angle=180,
                      fill_color=WHITE, fill_opacity=1,
                      stroke_color=DARK, stroke_width=0)
        small.shift(axes.c2p(1, 0))

        self.add(big, small)

        # 边界
        big_arc = Arc(radius=2, start_angle=0, angle=180, color=BLUE, stroke_width=2.5).shift(axes.c2p(2, 0))
        small_arc = Arc(radius=1, start_angle=0, angle=180, color=BLUE, stroke_width=2.5).shift(axes.c2p(1, 0))
        base = Line(axes.c2p(0, 0), axes.c2p(4, 0), color=DARK, stroke_width=2)
        self.add(big_arc, small_arc, base)

        # 形心
        centroid = Dot(axes.c2p(7/3, 28/(9*np.pi)), color=ACCENT, z_index=10)
        lab = MathTex(r"\left(\frac{7}{3},\ \frac{28}{9\pi}\right)",
                      color=ACCENT, font_size=22).next_to(centroid, UR, buff=0.05)
        self.add(centroid, lab)

        label = Text("组合区域形心（大减小）", font_size=22, color=DARK).to_edge(UP, buff=0.3)
        self.add(label)


# 全部场景注册
__all__ = [
    "Fig01_CurvedTopCylinder",
    "Fig02_AxisSymmetry",
    "Fig03_RotationSymmetry",
    "Fig04_ComparisonFourRegions",
    "Fig05_MeanValueTheorem",
    "Fig06_XTypeYType",
    "Fig07_PolarThreeCases",
    "Fig08_SwapOrderRegion",
    "Fig09_ArcSinRegion",
    "Fig10_PolarAnnulus",
    "Fig11_GaussianFirstQuadrant",
    "Fig12_JacobianIntuition",
    "Fig13_QuarterCircle",
    "Fig14_TriangleSubstitution",
    "Fig15_PappusPrinciple",
    "Fig16_CompositeCentroid",
]
