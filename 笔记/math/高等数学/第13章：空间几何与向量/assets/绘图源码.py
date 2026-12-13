"""第13章科学示意图。以真实坐标绘图，输出可缩放SVG和PNG校样。"""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Arc
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

OUT = Path(__file__).parent
plt.rcParams.update({
    "font.family": "Microsoft YaHei", "mathtext.fontset": "stix",
    "font.size": 12, "axes.unicode_minus": False,
    "svg.fonttype": "path", "savefig.facecolor": "white",
})
BLUE, TEAL, RED, GOLD = "#2563eb", "#0d9488", "#dc5b48", "#c28b17"
GRAY, INK = "#94a3b8", "#24354b"
made = []

def save(fig, name):
    fig.savefig(OUT / (name+".svg"), bbox_inches="tight", pad_inches=.18)
    fig.savefig(OUT / (name+".png"), dpi=170, bbox_inches="tight", pad_inches=.18)
    plt.close(fig)
    made.append(name)

def arrow(ax, start, end, color=BLUE, label=None, shift=(0,0)):
    start, end = np.array(start), np.array(end)
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", lw=2.5, color=color, mutation_scale=17))
    if label:
        p = (start+end)/2 + shift
        ax.text(*p, label, color=color, fontsize=15)

def frame2(ax, xlim, ylim):
    ax.set_xlim(xlim); ax.set_ylim(ylim); ax.set_aspect("equal"); ax.axis("off")

def right_angle(ax, corner, u, v, scale=.15):
    u=np.array(u)/np.linalg.norm(u)*scale
    v=np.array(v)/np.linalg.norm(v)*scale
    pts=np.array([corner+u,corner+u+v,corner+v])
    ax.plot(pts[:,0],pts[:,1],color=INK,lw=1)

def basic3(ax, lim=2.0, elev=23, azim=-56, zlim=None, positive=False):
    lower=-.2 if positive else -lim
    ax.set_xlim(lower,lim); ax.set_ylim(lower,lim)
    ax.set_zlim(*((lower,lim) if zlim is None else zlim))
    lo,hi=ax.get_zlim()
    ax.set_box_aspect((lim-lower,lim-lower,hi-lo),zoom=1.1)
    ax.set_position([.025,.11,.95,.78])
    ax.view_init(elev=elev,azim=azim)
    ax.set_axis_off()
    for p,label in [(np.array([lim,0,0]),"$x$"),
                    (np.array([0,lim,0]),"$y$"),
                    (np.array([0,0,hi]),"$z$")]:
        ax.quiver(0,0,0,*p,color="#64748b",linewidth=1.1,
                  arrow_length_ratio=.055,alpha=.9)
        ax.text(*(p*1.06),label,fontsize=13,color=INK)
    ax.text(0,0,0,"$O$",fontsize=10,color=INK)

def vec3(ax,a,b,color=BLUE,label=None):
    a,b=np.array(a),np.array(b)
    ax.quiver(*a,*(b-a),color=color,linewidth=2.4,arrow_length_ratio=.09)
    if label: ax.text(*(b*1.03),label,color=color,fontsize=14)

def poly3(ax, pts, color=BLUE, alpha=.1):
    ax.add_collection3d(Poly3DCollection([pts],facecolors=color,
                       edgecolors=color,alpha=alpha,linewidths=1.2))

def vector_figures():
    fig,axs=plt.subplots(1,2,figsize=(10.8,4.1))
    for ax in axs: frame2(ax,(-.6,3.8),(-1,2.7))
    ax=axs[0]
    arrow(ax,(0,0),(3.5,0),TEAL,"$\\mathbf{b}$",(.6,-.5))
    arrow(ax,(0,0),(2.4,2),BLUE,"$\\mathbf{a}$",(-.5,.35))
    ax.plot([2.4,2.4],[0,2],"--",color=GRAY,lw=1.5)
    arrow(ax,(0,0),(2.4,0),GOLD)
    ax.text(.5,-.45,r"$\operatorname{Prj}_{\mathbf{b}}\mathbf{a}>0$",fontsize=13,color=GOLD)
    ax.add_patch(Arc((0,0),1.1,1.1,theta1=0,theta2=math.degrees(math.atan2(2,2.4)),color=BLUE))
    ax.text(.65,.22,r"$\theta$")
    right_angle(ax,np.array([2.4,0]),(-1,0),(0,1))
    ax.set_title("同向投影：锐角",fontsize=16,pad=12)
    ax=axs[1]
    frame2(ax,(-2.8,3.4),(-1,2.7))
    arrow(ax,(0,0),(3,0),TEAL,"$\\mathbf{b}$",(.3,-.5))
    arrow(ax,(0,0),(-1.8,2),BLUE,"$\\mathbf{a}$",(-.5,.25))
    ax.plot([-1.8,-1.8],[0,2],"--",color=GRAY)
    arrow(ax,(0,0),(-1.8,0),GOLD)
    ax.text(-2.6,-.55,r"$\operatorname{Prj}_{\mathbf{b}}\mathbf{a}<0$",color=GOLD,fontsize=13)
    ax.set_title("反向投影：钝角",fontsize=16,pad=12)
    fig.suptitle("数量积与有向投影",fontsize=19,y=1.04)
    save(fig,"13-01_数量积与投影")

    fig=plt.figure(figsize=(6.8,5.5)); ax=fig.add_subplot(projection="3d")
    a=np.array([2.,0,0]); b=np.array([.8,1.7,0])
    basic3(ax,3.2,zlim=(-.2,3.8),positive=True)
    poly3(ax,[np.zeros(3),a,a+b,b],TEAL,.16)
    vec3(ax,[0,0,0],a,BLUE,r"$\mathbf{a}$")
    vec3(ax,[0,0,0],b,TEAL,r"$\mathbf{b}$")
    vec3(ax,[0,0,0],np.cross(a,b),RED,r"$\mathbf{a}\times\mathbf{b}$")
    fig.text(.5,.04,"底面面积 "+r"$|\mathbf{a}\times\mathbf{b}|$",ha="center",fontsize=16,color=TEAL)
    fig.suptitle("叉积：方向垂直底面，模长等于平行四边形面积",fontsize=16)
    save(fig,"13-02_叉积与面积")

    fig=plt.figure(figsize=(6.8,5.5)); ax=fig.add_subplot(projection="3d")
    a=np.array([1.7,0,0]); b=np.array([.5,1.4,0]); c=np.array([.3,.4,1.8])
    basic3(ax,2.7,zlim=(-.2,2.5),positive=True)
    base=[np.zeros(3),a,a+b,b]
    poly3(ax,base,TEAL,.15); poly3(ax,[p+c for p in base],BLUE,.08)
    for p in base:
        q=p+c; ax.plot(*np.array([p,q]).T,color=GRAY,lw=1.2)
    for v,col,lab in [(a,BLUE,r"$\mathbf{a}$"),(b,TEAL,r"$\mathbf{b}$"),(c,RED,r"$\mathbf{c}$")]:
        vec3(ax,np.zeros(3),v,col,lab)
    fig.suptitle("混合积：有向体积；取绝对值得几何体积",fontsize=16)
    fig.text(.5,.03,r"$V=|(\mathbf{a}\times\mathbf{b})\cdot\mathbf{c}|$",ha="center",fontsize=18)
    save(fig,"13-03_混合积与体积")

    fig=plt.figure(figsize=(6.8,5.4)); ax=fig.add_subplot(projection="3d")
    basic3(ax,2.2,positive=True); p=np.array([1.4,1.5,1.7])
    vec3(ax,np.zeros(3),p,BLUE,r"$\mathbf{a}=(a_1,a_2,a_3)$")
    feet=[np.array([p[0],0,0]),np.array([0,p[1],0]),np.array([0,0,p[2]])]
    for foot in feet: ax.plot(*np.array([foot,p]).T,ls="--",color=GRAY,lw=1)
    for i,label in enumerate([r"$\alpha$",r"$\beta$",r"$\gamma$"]):
        e=np.eye(3)[i]
        v=p/np.linalg.norm(p)
        angle=np.arccos(np.dot(e,v))
        tangent=(v-e*np.dot(e,v)); tangent/=np.linalg.norm(tangent)
        t=np.linspace(0,angle,40)
        pts=.7*(np.outer(np.cos(t),e)+np.outer(np.sin(t),tangent))
        ax.plot(*pts.T,color=[BLUE,TEAL,RED][i],lw=1.8)
        m=pts[len(pts)//2]*1.3; ax.text(*m,label,color=[BLUE,TEAL,RED][i],fontsize=14)
    fig.suptitle("方向角：与三个坐标轴正向的夹角",fontsize=17)
    fig.text(.5,.02,r"$\cos^2\alpha+\cos^2\beta+\cos^2\gamma=1$",ha="center",fontsize=17)
    save(fig,"13-04_方向角")

def geometry_figures():
    fig=plt.figure(figsize=(7,5.4));ax=fig.add_subplot(projection="3d")
    basic3(ax,2.1,zlim=(-.6,2.1))
    pts=np.array([[-1.7,-1.4,0],[1.7,-1.4,0],[1.7,1.4,0],[-1.7,1.4,0]])
    poly3(ax,pts,TEAL,.15)
    vec3(ax,[0,0,0],[0,0,1.8],RED,r"$\mathbf{n}$")
    vec3(ax,[-1.3,-.5,0],[1.4,.65,0],BLUE)
    ax.scatter([-1.3],[ -.5],[0],color=BLUE,s=20)
    ax.text(-1.5,-.65,-.18,"$P_0$");ax.text(1.55,.8,.15,"$P$")
    ax.text(-1.6,1.1,0,r"$\pi$",fontsize=18,color=TEAL)
    fig.suptitle("平面点法式：法向量垂直平面内的一切位移",fontsize=16)
    fig.text(.5,.02,r"$\mathbf{n}\cdot\overrightarrow{P_0P}=0$",ha="center",fontsize=18)
    save(fig,"13-05_平面点法式")

    fig,axs=plt.subplots(1,2,figsize=(11,4.5))
    ax=axs[0];frame2(ax,(-.4,4.4),(-.5,3))
    ax.plot([0,4],[0,0],color=TEAL,lw=2.4)
    arrow(ax,(.5,0),(2,0),TEAL,r"$\mathbf{s}$",(.1,-.45))
    ax.scatter([.5,2.9],[0,2.1],color=[TEAL,BLUE],s=35)
    ax.text(.45,-.4,"$M_0$");ax.text(3.02,2.12,"$M$")
    ax.plot([2.9,2.9],[0,2.1],color=RED,lw=2)
    ax.text(3.03,1,"$d$",color=RED)
    ax.plot([.5,2.9],[0,2.1],color=BLUE,lw=1.7)
    right_angle(ax,np.array([2.9,0]),(-1,0),(0,1))
    ax.text(4,0.1,"$L$",color=TEAL)
    ax.set_title("点到直线：底 × 高 = 叉积模",fontsize=15)
    ax=axs[1];frame2(ax,(-.4,4.4),(-.5,3))
    ax.add_patch(Polygon([[.1,-.2],[3.2,-.2],[4.1,.5],[1,.5]],facecolor="#e0f2f1",edgecolor=TEAL))
    ax.scatter([2.4],[2.4],color=BLUE,s=35);ax.text(2.55,2.43,"$P$")
    ax.scatter([2.4],[.2],color=TEAL,s=25);ax.text(2.55,.2,"$H$")
    ax.plot([2.4,2.4],[.2,2.4],color=RED,lw=2)
    ax.text(2.55,1.3,"$d$",color=RED)
    arrow(ax,(1.1,.2),(1.1,1.3),TEAL,r"$\mathbf{n}$",(-.25,.1))
    right_angle(ax,np.array([2.4,.2]),(-1,0),(0,1))
    ax.set_title("点到平面：沿法向量取垂直分量",fontsize=15)
    fig.tight_layout(pad=2)
    save(fig,"13-06_距离的几何意义")

    fig,axs=plt.subplots(1,3,figsize=(12,4))
    for ax in axs:frame2(ax,(-.4,3.4),(-.6,2.4))
    ax=axs[0]
    arrow(ax,(0,0),(3,0),BLUE,r"$\mathbf{s}_1$",(.1,-.45))
    arrow(ax,(0,0),(2.1,1.8),TEAL,r"$\mathbf{s}_2$",(-.2,.25))
    ax.add_patch(Arc((0,0),1.2,1.2,theta1=0,theta2=40.6,color=RED,lw=1.7))
    ax.text(.7,.2,r"$\theta$",color=RED);ax.set_title("两直线：方向向量夹角",fontsize=13)
    ax=axs[1]
    ax.plot([-.2,3.2],[0,0],color=TEAL,lw=2)
    arrow(ax,(0,0),(0,2.0),TEAL,r"$\mathbf{n}$",(-.3,0))
    arrow(ax,(0,0),(2.8,1.55),BLUE,r"$\mathbf{s}$",(.15,.25))
    ax.add_patch(Arc((0,0),1.3,1.3,theta1=0,theta2=29,color=RED,lw=1.7))
    ax.text(.7,.16,r"$\theta$",color=RED)
    ax.add_patch(Arc((0,0),1.8,1.8,theta1=29,theta2=90,color=GOLD,lw=1.4))
    ax.text(.52,.76,r"$\varphi$",color=GOLD)
    ax.set_title("线面角：与法向夹角互余",fontsize=13)
    ax=axs[2]
    ax.plot([-.3,3],[0,0],color=BLUE,lw=2)
    angle=np.deg2rad(35)
    end=2.9*np.array([np.cos(angle),np.sin(angle)])
    ax.plot([0,end[0]],[0,end[1]],color=TEAL,lw=2)
    arrow(ax,(1.3,0),(1.3,1.65),BLUE,r"$\mathbf{n}_1$",(-.25,0))
    foot=1.25*np.array([np.cos(angle),np.sin(angle)])
    tip=foot+1.3*np.array([-np.sin(angle),np.cos(angle)])
    arrow(ax,foot,tip,TEAL,r"$\mathbf{n}_2$",(-.4,.1))
    ax.set_title("两平面：法向量夹角的锐角",fontsize=13)
    fig.tight_layout(pad=1.8)
    save(fig,"13-07_三类夹角")

    fig=plt.figure(figsize=(7,5.5));ax=fig.add_subplot(projection="3d")
    basic3(ax,2.3,elev=21)
    t=np.linspace(-1.6,1.6,20)
    for angle,col in [(0,BLUE),(.7,TEAL),(1.4,GOLD)]:
        u=np.array([np.cos(angle),np.sin(angle),0])
        pts=[-1.5*u+[0,0,-1.6],1.5*u+[0,0,-1.6],
             1.5*u+[0,0,1.6],-1.5*u+[0,0,1.6]]
        poly3(ax,pts,col,.1)
    ax.plot(np.zeros_like(t),np.zeros_like(t),t,color=RED,lw=3)
    ax.text(0,0,1.85,"$L$",color=RED,fontsize=16)
    fig.suptitle("平面束：所有成员经过同一条交线",fontsize=17)
    fig.text(.5,.02,r"$\mu F_1+\nu F_2=0,\quad(\mu,\nu)\ne(0,0)$",ha="center",fontsize=17)
    save(fig,"13-08_平面束")

def curve_figures():
    fig=plt.figure(figsize=(7.5,5.6));ax=fig.add_subplot(projection="3d")
    basic3(ax,1.8,elev=26)
    t=np.linspace(0,2*np.pi,280);x=np.cos(t);y=np.sin(t);z=x+y
    uu,vv=np.meshgrid(np.linspace(-1.4,1.4,2),np.linspace(-1.4,1.4,2))
    ax.plot_surface(uu,vv,0*uu,color="#cbd5e1",alpha=.12,shade=False)
    ax.plot(x,y,z,color=BLUE,lw=2.8,label=r"$\Gamma$")
    ax.plot(x,y,0*z,color=TEAL,lw=2.8)
    for a in np.linspace(0,2*np.pi,9)[:-1]:
        px,py=np.cos(a),np.sin(a)
        ax.plot([px,px],[py,py],[0,px+py],ls="--",color=GRAY,lw=.9)
    ax.text(.7,-.8,1.4,r"$\Gamma$",color=BLUE,fontsize=16)
    ax.text(-1.35,-.6,0,r"$\Gamma_{xy}$",color=TEAL,fontsize=16)
    fig.suptitle("空间曲线与在 xy 平面上的投影",fontsize=17)
    fig.text(.5,.01,r"$\Gamma:\ x^2+y^2=1,\ z=x+y \qquad \Gamma_{xy}:\ x^2+y^2=1,\ z=0$",ha="center",fontsize=14)
    save(fig,"13-09_空间曲线与投影")

    fig=plt.figure(figsize=(7,5.6));ax=fig.add_subplot(projection="3d")
    basic3(ax,2.2,elev=26,azim=-62,zlim=(-.5,2.8))
    z=np.linspace(0,2.2,55);tt=np.linspace(0,2*np.pi,90)
    T,Z=np.meshgrid(tt,z);R=np.sqrt(2*Z)
    ax.plot_surface(R*np.cos(T),R*np.sin(T),Z,color="#60a5fa",alpha=.28,linewidth=0)
    ax.plot_wireframe(R*np.cos(T),R*np.sin(T),Z,rstride=9,cstride=14,color=BLUE,alpha=.42,lw=.65)
    ax.plot(np.zeros_like(z),-np.sqrt(2*z),z,color=RED,lw=3)
    ring=np.linspace(0,2*np.pi,220);r=np.sqrt(2*1.25)
    ax.plot(r*np.cos(ring),r*np.sin(ring),ring*0+1.25,color=GOLD,lw=2.1)
    ax.plot([0,0],[-r,0],[1.25,1.25],ls="--",color=GRAY)
    ax.text(0,-r,1.4,"母线",color=RED,fontsize=12)
    ax.text(r,0,1.4,"旋转圆",color=GOLD,fontsize=12)
    fig.suptitle("抛物线母线绕 z 轴旋转：保持高度与轴距",fontsize=16)
    fig.text(.5,.01,r"$y^2=2z,\ x=0 \quad\longmapsto\quad x^2+y^2=2z$",ha="center",fontsize=17)
    save(fig,"13-10_旋转曲面生成")

    fig=plt.figure(figsize=(7.5,5.9));ax=fig.add_subplot(projection="3d")
    basic3(ax,2.4,elev=27,azim=-58,zlim=(-.2,3.2))
    z=np.linspace(0,2.4,55);t=np.linspace(0,2*np.pi,90)
    T,Z=np.meshgrid(t,z);R=Z
    X,Y=R*np.cos(T),R*np.sin(T)
    ax.plot_surface(X,Y,Z,color="#60a5fa",alpha=.27,linewidth=0)
    ax.plot_wireframe(X,Y,Z,rstride=8,cstride=14,color=BLUE,alpha=.4,lw=.65)
    XX,YY=np.meshgrid(np.linspace(0,2.2,35),np.linspace(-1.3,1.3,35))
    ax.plot_surface(XX,YY,np.sqrt(2*XX),color="#f4b34d",alpha=.12,shade=False,linewidth=0)
    ax.plot(np.zeros_like(z),-z,z,color=RED,lw=2.7)
    t=np.linspace(0,2*np.pi,220)
    cx,cy=1+np.cos(t),np.sin(t);cz=np.sqrt(2*cx)
    ax.plot(cx,cy,cz,color=GOLD,lw=3.2)
    ax.plot(cx,cy,0*t,color=TEAL,lw=3)
    for a in [0,np.pi/2,np.pi,3*np.pi/2]:
        px,py=1+np.cos(a),np.sin(a)
        ax.plot([px]*2,[py]*2,[0,np.sqrt(2*px)],ls="--",color=GRAY,lw=1)
    fig.suptitle("上半圆锥面与抛物柱面的交线及其投影",fontsize=16)
    fig.text(.5,.01,r"$\Gamma:\ x^2+y^2=z^2,\ z\geq0\quad \Sigma:\ z^2=2x\quad \Gamma_{xy}:\ (x-1)^2+y^2=1$",ha="center",fontsize=13,color=INK)
    save(fig,"13-11_圆锥交线与圆投影")

    fig=plt.figure(figsize=(7.2,5.6));ax=fig.add_subplot(projection="3d")
    basic3(ax,1.5,elev=30,azim=-110)
    t=np.linspace(-1,1,200);curve=np.array([t,t*t, .7*t*t*t]).T
    ax.plot(*curve.T,color=BLUE,lw=2.6)
    t0=.45;p=np.array([t0,t0*t0,.7*t0**3]);s=np.array([1,2*t0,2.1*t0*t0])
    s/=np.linalg.norm(s)
    axis=np.eye(3)[np.argmin(np.abs(s))]
    u=np.cross(s,axis);u/=np.linalg.norm(u);v=np.cross(s,u)
    pts=[p+du*u+dv*v for du,dv in [(-.85,-.85),(.85,-.85),(.85,.85),(-.85,.85)]]
    poly3(ax,pts,TEAL,.15)
    ax.plot(*np.array([p-1.2*s,p+1.2*s]).T,color=RED,lw=2.2)
    ax.scatter(*p,color=INK,s=30)
    vec3(ax,p,p+.85*s,RED,r"$\mathbf{r}'(t_0)$")
    ax.text(*(p+np.array([-.3,.1,.1])),"$P_0$",fontsize=14)
    fig.suptitle("空间曲线：切向量同时是法平面的法向量",fontsize=16)
    fig.text(.5,.02,"蓝色：曲线    红色：切线    绿色：法平面",ha="center",fontsize=12)
    save(fig,"13-12_切线与法平面")

def surface_figures():
    t=np.linspace(0,2*np.pi,90)
    defs=[
        ("13-13_椭球面","椭球面",r"$x^2/1.5^2+y^2+z^2/1.2^2=1$"),
        ("13-14_单叶双曲面","单叶双曲面",r"$x^2+y^2-z^2=1$"),
        ("13-15_双叶双曲面","双叶双曲面（沿 y 轴分成两叶）",r"$-x^2+y^2-z^2=1$"),
        ("13-16_椭圆抛物面","椭圆抛物面",r"$z=x^2+y^2$"),
        ("13-17_椭圆锥面","椭圆锥面",r"$x^2+y^2=z^2$"),
        ("13-18_双曲抛物面","双曲抛物面",r"$z=-x^2+y^2$"),
        ("13-19_马鞍面xy","双曲抛物面（另一坐标形式）",r"$z=xy$"),
        ("13-20_椭圆柱面","椭圆柱面",r"$x^2/1.4^2+y^2=1$"),
        ("13-21_双曲柱面","双曲柱面",r"$x^2-y^2=1$"),
        ("13-22_抛物柱面","抛物柱面",r"$y=x^2$"),
    ]
    def draw(ax,X,Y,Z,col):
        ax.plot_surface(X,Y,Z,color=col,alpha=.78,linewidth=0,antialiased=True)
        ax.plot_wireframe(X,Y,Z,rstride=8,cstride=13,color="#234c75",alpha=.37,lw=.5)
    for i,(name,title,eq) in enumerate(defs):
        fig=plt.figure(figsize=(6.5,5.7));ax=fig.add_subplot(projection="3d")
        limit=1.75 if i in [0,3,5,6] else 2.15
        basic3(ax,limit,elev=28,azim=-76 if i==6 else -54,
               zlim=(-.2,2.25) if i==3 else None)
        if i==0:
            T,V=np.meshgrid(t,np.linspace(0,np.pi,55))
            draw(ax,1.5*np.sin(V)*np.cos(T),np.sin(V)*np.sin(T),1.2*np.cos(V),"#60a5fa")
        elif i==1:
            T,Z=np.meshgrid(t,np.linspace(-1.65,1.65,55));R=np.sqrt(1+Z*Z)
            draw(ax,R*np.cos(T),R*np.sin(T),Z,"#5bbfba")
        elif i==2:
            T,R=np.meshgrid(t,np.linspace(0,1.5,50));Z=np.sqrt(1+R*R)
            for sign in [-1,1]:draw(ax,R*np.cos(T),sign*Z,R*np.sin(T),"#7c9fe7")
        elif i==3:
            T,R=np.meshgrid(t,np.linspace(0,1.4,50))
            draw(ax,R*np.cos(T),R*np.sin(T),R*R,"#5bbfba")
        elif i==4:
            T,Z=np.meshgrid(t,np.linspace(-1.9,1.9,60));R=np.abs(Z)
            draw(ax,R*np.cos(T),R*np.sin(T),Z,"#60a5fa")
        elif i in [5,6]:
            X,Y=np.meshgrid(np.linspace(-1.25,1.25,60),np.linspace(-1.25,1.25,60))
            Z=-X*X+Y*Y if i==5 else X*Y
            draw(ax,X,Y,Z,"#70b5c1")
            for value,col in [(-.8,RED),(.8,GOLD)]:
                xs=np.linspace(-1.25,1.25,150)
                ax.plot(xs,xs*0+value,-xs*xs+value*value if i==5 else xs*value,color=col,lw=2)
        elif i==7:
            T,Z=np.meshgrid(t,np.linspace(-1.8,1.8,55))
            draw(ax,1.4*np.cos(T),np.sin(T),Z,"#60a5fa")
        elif i==8:
            V,Z=np.meshgrid(np.linspace(-1.3,1.3,60),np.linspace(-1.8,1.8,55))
            for sign in [-1,1]:draw(ax,sign*np.cosh(V),np.sinh(V),Z,"#5bbfba")
        else:
            X,Z=np.meshgrid(np.linspace(-1.3,1.3,60),np.linspace(-1.8,1.8,55))
            draw(ax,X,X*X,Z,"#7c9fe7")
        fig.suptitle(title,fontsize=20,y=.98)
        fig.text(.5,.03,eq,ha="center",fontsize=20,color=INK)
        if i in [1,2,4,7,8,9]:
            fig.text(.5,.0,"图中仅显示有限范围；曲面沿相应方向无限延伸",ha="center",fontsize=10,color="#64748b")
        save(fig,name)

def contact_sheets():
    groups=[made[:6],made[6:12],made[12:]]
    for k,group in enumerate(groups,1):
        fig,axes=plt.subplots(math.ceil(len(group)/2),2,figsize=(12,5.1*math.ceil(len(group)/2)))
        for i,name in enumerate(group):
            ax=axes.flat[i]
            ax.imshow(plt.imread(OUT/(name+".png")))
            ax.axis("off")
            ax.set_title(name,fontsize=13)
        fig.tight_layout(pad=.5)
        fig.savefig(OUT/(f"校样{k}.png"),dpi=110)
        plt.close(fig)

if __name__=="__main__":
    vector_figures()
    geometry_figures()
    curve_figures()
    surface_figures()
    contact_sheets()
    print(f"已绘制 {len(made)} 张SVG与PNG；另有3张校样拼图。")
