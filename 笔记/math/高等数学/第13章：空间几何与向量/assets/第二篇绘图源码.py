"""第13章第二批示意图；复用第一批的字体、颜色及等单位坐标设置。"""
from pathlib import Path
import importlib.util
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

OUT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("chapter13_style",OUT/"绘图源码.py")
style=importlib.util.module_from_spec(spec)
spec.loader.exec_module(style)
BLUE,TEAL,RED,GOLD=style.BLUE,style.TEAL,style.RED,style.GOLD
GRAY,INK=style.GRAY,style.INK
made=[]

def save(fig,name):
    fig.savefig(OUT/(name+".svg"),bbox_inches="tight",pad_inches=.18)
    fig.savefig(OUT/(name+".png"),dpi=180,bbox_inches="tight",pad_inches=.18)
    plt.close(fig)
    made.append(name)

def surface_tangent():
    fig=plt.figure(figsize=(7.4,5.9))
    ax=fig.add_subplot(projection="3d")
    style.basic3(ax,1.7,elev=27,azim=-58,zlim=(-.5,1.7))
    X,Y=np.meshgrid(np.linspace(-1.4,1.4,50),np.linspace(-1.4,1.4,50))
    Z=.3*X*X+.2*Y*Y
    ax.plot_surface(X,Y,Z,color="#60a5fa",alpha=.48,linewidth=0)
    ax.plot_wireframe(X,Y,Z,rstride=7,cstride=7,color=BLUE,alpha=.35,lw=.55)
    p=np.array([.5,.5,.125])
    u,v=np.meshgrid(np.linspace(-.6,1.5,2),np.linspace(-.6,1.5,2))
    plane=.125+.3*(u-.5)+.2*(v-.5)
    ax.plot_surface(u,v,plane,color=TEAL,alpha=.18,shade=False)
    boundary=np.array([[-.6,-.6],[1.5,-.6],[1.5,1.5],[-.6,1.5],[-.6,-.6]])
    bz=.125+.3*(boundary[:,0]-.5)+.2*(boundary[:,1]-.5)
    ax.plot(boundary[:,0],boundary[:,1],bz,color=TEAL,lw=1.5)
    n=np.array([-.3,-.2,1.])
    endpoints=np.array([p-.45*n,p+1.15*n])
    ax.plot(*endpoints.T,color=RED,lw=2.3)
    style.vec3(ax,p,p+.85*n,RED)
    ax.scatter(*p,color=INK,s=35)
    ax.text(*(p+[.13,.15,-.1]),"$P_0$",fontsize=14)
    ax.text(*(p+1.15*n+[.08,.08,.05]),r"$\mathbf{n}$",color=RED,fontsize=16)
    ax.text(1.5,-.6,plane[0,-1]-.1,"切平面",color=TEAL,fontsize=13)
    fig.suptitle("曲面、切平面与法线",fontsize=19)
    fig.text(.5,.01,r"$z=0.3x^2+0.2y^2,\quad P_0=(0.5,0.5,0.125),\quad\mathbf{n}=(-0.3,-0.2,1)$",
             ha="center",fontsize=15)
    save(fig,"13-23_曲面切平面与法线")

def gradient_direction():
    fig,axs=plt.subplots(1,2,figsize=(11.5,5.2))
    ax=axs[0]
    xx,yy=np.meshgrid(np.linspace(-2,2,200),np.linspace(-1.8,2.0,200))
    cs=ax.contour(xx,yy,xx*xx+2*yy*yy,levels=[.5,1,1.98,4,6],colors=GRAY,linewidths=1)
    ax.clabel(cs,inline=True,fontsize=9,fmt="%g")
    p=np.array([1.,.7]);g=np.array([2.,2.8])
    e=np.array([np.cos(np.deg2rad(12)),np.sin(np.deg2rad(12))])
    # 仅为排版统一缩放梯度及其投影；方向向量仍为单位向量。
    scale=.45
    style.arrow(ax,p,p+scale*g,BLUE,r"$\nabla f$",(-.05,.23))
    style.arrow(ax,p,p+1.55*e,TEAL,r"$\mathbf{e}$",(.25,-.22))
    proj=scale*g.dot(e)*e
    style.arrow(ax,p,p+proj,GOLD)
    ax.plot([p[0]+scale*g[0],p[0]+proj[0]],[p[1]+scale*g[1],p[1]+proj[1]],
            ls="--",color=GOLD,lw=1.3)
    a1=np.rad2deg(np.arctan2(e[1],e[0]))
    a2=np.rad2deg(np.arctan2(g[1],g[0]))
    ax.add_patch(Arc(p,.65,.65,theta1=a1,theta2=a2,color=RED,lw=1.5))
    ax.text(1.4,.9,r"$\theta$",color=RED)
    ax.scatter(*p,color=INK,s=30)
    ax.text(.65,.65,"$P_0$",fontsize=12)
    ax.text(-1.7,2.4,"灰线：等值线",color="#64748b",fontsize=11)
    ax.set_aspect("equal")
    ax.set_xlim(-1.8,3);ax.set_ylim(-1.9,2.7)
    ax.set_xlabel("$x$");ax.set_ylabel("$y$",rotation=0)
    ax.spines[["top","right"]].set_visible(False)
    ax.set_title("梯度垂直等值线；方向导数是梯度在方向上的投影",fontsize=13)
    ax=axs[1]
    theta=np.linspace(0,np.pi,300)
    ax.plot(theta/np.pi,np.cos(theta),color=BLUE,lw=2.5)
    ax.scatter([0,.5,1],[1,0,-1],color=[TEAL,GOLD,RED],s=38,zorder=3)
    ax.axhline(0,color=GRAY,lw=1)
    ax.set_xticks([0,.5,1],["$0$",r"$\pi/2$",r"$\pi$"])
    ax.set_yticks([-1,0,1])
    ax.set_xlim(-.06,1.06);ax.set_ylim(-1.3,1.3)
    ax.set_xlabel(r"$\theta$（方向与梯度的夹角）",fontsize=12)
    ax.set_ylabel(r"$\frac{\partial f}{\partial \mathbf{e}}/|\nabla f|$",fontsize=14)
    ax.text(.05,1.06,"同向：最大值",color=TEAL,fontsize=11)
    ax.text(.53,.12,"垂直：零",color=GOLD,fontsize=11)
    ax.text(.55,-1.18,"反向：最小值",color=RED,fontsize=11)
    ax.spines[["top","right"]].set_visible(False)
    ax.set_title(r"$\frac{\partial f}{\partial \mathbf{e}}=|\nabla f|\cos\theta$",fontsize=18)
    fig.tight_layout(pad=2.5)
    save(fig,"13-24_梯度垂直等值线")

def example_directions():
    fig,ax=plt.subplots(figsize=(6.5,6.0))
    p=np.array([1.,2.]);p1=np.array([2.,3.]);p2=np.array([1.,0.])
    e1=np.array([1.,1.])/np.sqrt(2)
    e2=np.array([0.,-1.])
    ax.plot([p[0],p1[0]],[p[1],p1[1]],ls="--",color=GRAY,lw=1)
    ax.plot([p[0],p2[0]],[p[1],p2[1]],ls="--",color=GRAY,lw=1)
    style.arrow(ax,p,p+e1,TEAL)
    style.arrow(ax,p,p+e2,RED)
    style.arrow(ax,p,p+np.array([1.,3.]),BLUE)
    for point,label,offset in [(p,"$P_0(1,2)$",(-.86,.05)),(p1,"$P_1(2,3)$",(.13,-.05)),
                                (p2,"$P_2(1,0)$",(.12,.1))]:
        ax.scatter(*point,color=INK,s=26)
        ax.text(*(point+offset),label,fontsize=13)
    ax.text(1.88,4.1,r"$\nabla f(P_0)=(1,3)$",color=BLUE,fontsize=16)
    ax.text(1.72,2.25,r"$\mathbf{e}_1$",color=TEAL,fontsize=16)
    ax.text(.64,1,r"$\mathbf{e}_2$",color=RED,fontsize=16)
    ax.set_xlim(-.2,3.2);ax.set_ylim(-.35,5.6);ax.set_aspect("equal")
    ax.set_xlabel("$x$");ax.set_ylabel("$y$",rotation=0)
    ax.spines[["top","right"]].set_visible(False)
    ax.set_title("由两个不共线方向恢复梯度",fontsize=15,pad=20)
    save(fig,"13-25_两方向定梯度")

def vector_fields():
    fig,axs=plt.subplots(1,3,figsize=(12,4.6))
    X,Y=np.meshgrid(np.linspace(-1,1,9),np.linspace(-1,1,9))
    defs=[(X,Y,TEAL,"源场",r"$\mathbf{A}=(x,y,0)$",r"$\mathrm{div}\,\mathbf{A}=2,\quad\mathrm{rot}\,\mathbf{A}=\mathbf{0}$"),
          (-X,-Y,BLUE,"汇场",r"$\mathbf{A}=(-x,-y,0)$",r"$\mathrm{div}\,\mathbf{A}=-2,\quad\mathrm{rot}\,\mathbf{A}=\mathbf{0}$"),
          (-Y,X,RED,"旋转场",r"$\mathbf{A}=(-y,x,0)$",r"$\mathrm{div}\,\mathbf{A}=0,\quad\mathrm{rot}\,\mathbf{A}=2\mathbf{k}$")]
    for ax,(U,V,col,title,eq,calc) in zip(axs,defs):
        ax.quiver(X,Y,U,V,color=col,angles="xy",scale_units="xy",scale=3,width=.005)
        ax.axhline(0,color=GRAY,lw=.7);ax.axvline(0,color=GRAY,lw=.7)
        ax.set_aspect("equal");ax.set_xlim(-1.4,1.4);ax.set_ylim(-1.4,1.4)
        ax.set_xticks([-1,0,1]);ax.set_yticks([-1,0,1])
        ax.set_title(title+"\n"+eq,fontsize=15,pad=10)
        ax.set_xlabel("$x$");ax.set_ylabel("$y$",rotation=0)
        ax.text(.5,-.27,calc,transform=ax.transAxes,ha="center",fontsize=13)
        ax.spines[["top","right"]].set_visible(False)
    fig.tight_layout(pad=2.2)
    fig.text(.5,-.06,"箭头按统一比例缩放；旋转场为从 z 轴正向向原点看时的逆时针方向",ha="center",fontsize=11,color=INK)
    save(fig,"13-26_散度与旋度示意")

def cylinder_direction():
    fig=plt.figure(figsize=(7.4,6))
    ax=fig.add_subplot(projection="3d")
    style.basic3(ax,1.7,elev=30,azim=-125,zlim=(-1.6,1.8))
    u=np.linspace(-np.pi,np.pi,70);t=np.linspace(-1.25,1.25,45)
    U,T=np.meshgrid(u,t)
    X=.5*np.sin(U)+.5*T
    Y=U/np.pi+np.sqrt(2)/np.pi*T
    Z=T
    ax.plot_surface(X,Y,Z,color="#60a5fa",alpha=.35,linewidth=0)
    for angle in np.linspace(-np.pi,np.pi,9):
        ax.plot(.5*np.sin(angle)+.5*t,angle/np.pi+np.sqrt(2)/np.pi*t,t,color=TEAL,lw=1.4)
    ax.plot(.5*np.sin(u),u/np.pi,0*u,color=GOLD,lw=2.8)
    v=np.array([.5,np.sqrt(2)/np.pi,1.])
    style.vec3(ax,[0,0,0],v,BLUE)
    n=np.array([-2.,np.pi,1-np.sqrt(2)])
    style.vec3(ax,[0,0,0],.35*n,RED)
    ax.text(*(1.07*v),r"$\mathbf{v}$",color=BLUE,fontsize=16)
    ax.text(*(.35*n+[.1,.15,.1]),r"$\mathbf{n}$",color=RED,fontsize=16)
    fig.suptitle("柱面的平行母线与固定方向",fontsize=19)
    fig.text(.5,.03,r"$2x-z=\sin(\pi y-\sqrt{2}z),\quad \mathbf{v}=(1/2,\sqrt{2}/\pi,1)$",
             ha="center",fontsize=15)
    fig.text(.5,0,"金色：z=0 的准线    绿色：平行母线    红色：一点处的法向方向",ha="center",fontsize=11)
    save(fig,"13-27_柱面的固定母线方向")

def contact():
    fig,axs=plt.subplots(3,2,figsize=(12,15.2))
    for ax,name in zip(axs.flat,made):
        ax.imshow(plt.imread(OUT/(name+".png")))
        ax.axis("off")
        ax.set_title(name,fontsize=13)
    axs.flat[-1].axis("off")
    fig.tight_layout(pad=.5)
    fig.savefig(OUT/"校样4.png",dpi=110)
    plt.close(fig)

if __name__=="__main__":
    surface_tangent()
    gradient_direction()
    example_directions()
    vector_fields()
    cylinder_direction()
    contact()
    print("已绘制第二篇5张SVG与PNG，并生成校样4。")
