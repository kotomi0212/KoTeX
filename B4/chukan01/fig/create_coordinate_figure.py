"""Generate the coordinate-system schematic used in main.tex."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, (ax, bx) = plt.subplots(2, 1, figsize=(7, 7.6), height_ratios=[1.5, 1])
ink, blue, orange = "#202a35", "#17619a", "#b75b16"
for a in (ax, bx):
    a.set_aspect("equal")
    a.axis("off")

def arrow(a, start, end, label=None, offset=(0, 0), color=ink, size=10):
    a.annotate("", xy=end, xytext=start,
               arrowprops=dict(arrowstyle="->", color=color, lw=1.3))
    if label:
        a.text((start[0]+end[0])/2+offset[0],
               (start[1]+end[1])/2+offset[1], label,
               ha="center", va="center", color=color, fontsize=size)

ax.set(xlim=(-1.1, 5.8), ylim=(-.7, 4.1))
ax.text(-1, 3.85, "(a) Geometry and translational coordinates", weight="bold")
ax.add_patch(Rectangle((.4, .05), 2.45, .24, fc="#e3e9ee", ec=ink))
for px in (.8, 2.45):
    ax.add_patch(Circle((px, -.02), .12, fc="white", ec=ink))
A, C, E = (1.25, .29), (1.7, 1.74), (2.15, 3.19)
ax.plot([A[0], E[0]], [A[1], E[1]], color=ink, lw=4)
ax.plot([A[0], A[0]], [A[1], E[1]], "--", color="#8a949c", lw=1)
for pt, label, color in [(A,"Ankle (cart origin)",ink), (C,"COM (midpoint)",blue), (E,"Eye (upper end)",orange)]:
    ax.plot(*pt, "o", color=color, ms=7)
    ax.text(pt[0]+.15, pt[1]+(.26 if pt == A else .03), label, va="center", color=color)
ax.add_patch(Arc(A, 1.2, 1.2, theta1=72.8, theta2=90, color=ink))
ax.text(1.33, 1.03, r"$\theta$")
arrow(ax, (-.75,-.38), (4.95,-.38), r"Laboratory $X$", (0,-.18))
ax.text(-.83,-.39,"O",ha="right",va="center")
arrow(ax, (-.75,-.06), (A[0],-.06), r"$X_s$", (0,.18))
arrow(ax, A, (4.9,A[1]), r"Cart $x$", (1,.17), blue)
for pt in (C,E):
    ax.plot([A[0],pt[0]],[pt[1],pt[1]], ":", color="#8a949c")
arrow(ax,(A[0],1.45),(C[0],1.45),r"$x_b$",(0,-.2),blue)
arrow(ax,(A[0],2.85),(E[0],2.85),r"$x_e=2x_b$",(-.1,-.23),orange)
ax.text(4.0,2.2,r"$l_e=2l_b$",fontsize=12)
ax.text(4.0,1.75,r"$X_e=X_s+x_e$",fontsize=11)
ax.text(4.0,1.3,r"$X_b=X_s+x_b$",fontsize=11)

bx.set(xlim=(-1.1,5.8),ylim=(-.55,2.35))
bx.text(-1,2.12,"(b) Space translating relative to the eye",weight="bold")
eye=(.2,.7)
bx.plot(*eye,"o",color=orange,ms=8)
bx.text(.2,.42,"Eye origin",ha="center",color=orange)
arrow(bx,eye,(5.1,.7),r"Eye-centered horizontal axis",(0,-.48))
for px in (2.5,3.1,3.7,4.3):
    bx.plot([px,px],[.85,1.45],color="#a7b7c4",lw=1)
for py in (.85,1.15,1.45):
    bx.plot([2.5,4.3],[py,py],color="#a7b7c4",lw=1)
arrow(bx,(2.8,1.72),(4.15,1.72),r"$V_{\mathrm{env}}$",(0,.17),blue)
arrow(bx,(.2,1.05),(1.55,1.05),r"$\dot{X}_e$",(0,.22),orange)
bx.text(2.7,-.25,r"$v_{\mathrm{rel}}=V_{\mathrm{env}}-\dot{X}_e$",ha="center",fontsize=14)
fig.subplots_adjust(left=.035,right=.98,top=.985,bottom=.035,hspace=.08)
out=Path(__file__).parent
fig.savefig(out/"coordinate_frames.png",dpi=300,facecolor="white")
fig.savefig(out/"coordinate_frames.pdf",facecolor="white")
