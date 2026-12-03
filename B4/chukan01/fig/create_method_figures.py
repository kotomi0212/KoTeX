"""Draw the model diagram and an explicit experiment-photo placeholder."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

out = Path(__file__).parent
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12})
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.set(xlim=(0, 10), ylim=(0, 4.2), aspect='equal')
ax.axis('off')

def arrow(points):
    for a, b in zip(points[:-2], points[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color='#263746', lw=1.3)
    ax.annotate('', xy=points[-1], xytext=points[-2],
                arrowprops={'arrowstyle':'->', 'lw':1.3, 'color':'#263746'})

def box(x, y, w, h, label):
    ax.add_patch(Rectangle((x, y), w, h, ec='#263746', fc='#f1f5f8', lw=1.3))
    ax.text(x+w/2, y+h/2, label, ha='center', va='center')

ax.text(.1,3.55,'Fixed support surface; translational visual motion',fontsize=12)
ax.add_patch(Circle((1.65,2.6), .22, ec='#263746', fc='white'))
ax.text(1.6,2.6,'+',ha='center',va='center',fontsize=12)
ax.text(1.88,2.24,'−',ha='center',va='center',fontsize=13)
ax.text(.12,2.86,r'$v_{\mathrm{VR}}$',ha='left')
arrow([(.1,2.6),(1.43,2.6)])
arrow([(1.87,2.6),(3.5,2.6)])
ax.text(2.65,2.88,r'$v_{\mathrm{rel}}$',ha='center')
box(3.5,2.05,2.15,1.1,r'$\dfrac{\gamma_v}{1+T_v s}$')
arrow([(5.65,2.6),(7.15,2.6)])
ax.text(6.4,2.88,r'$\bar{x}_b$',ha='center')
box(7.15,2.05,1.25,1.1,r'$H(s)$')
arrow([(8.4,2.6),(9.9,2.6)])
ax.text(9.65,2.88,r'$x_b$',ha='center')
box(4.2,.6,1.7,.7,r'$2s$')
arrow([(9.05,2.6),(9.05,.95),(5.9,.95)])
arrow([(4.2,.95),(1.65,.95),(1.65,2.38)])
ax.plot(9.05,2.6,'o',ms=4,color='#263746')
ax.text(2.9,1.2,r'$\dot{X}_e=2\dot{x}_b$',ha='center',fontsize=11)
ax.text(5,.1,r'$H(s)$: body dynamics + delayed PD control + gravity compensation',ha='center',fontsize=10)
fig.subplots_adjust(left=.01,right=.99,bottom=.02,top=.98)
fig.savefig(out/'visual_feedback_blocks.png',dpi=300,facecolor='white')
plt.close(fig)

fig, ax = plt.subplots(figsize=(7,3.6))
ax.set(xlim=(0,1),ylim=(0,1))
ax.axis('off')
ax.add_patch(Rectangle((.025,.06),.95,.88,ec='#607080',fc='#f3f5f7',lw=1.5,ls='--'))
ax.text(.5,.65,'実験風景の写真を挿入予定',ha='center',va='center',fontsize=21,fontfamily='Yu Gothic')
ax.text(.5,.39,'HMD装着・固定床反力計上での立位\nVR視覚刺激・頭部計測の配置を示す',ha='center',va='center',fontsize=14,fontfamily='Yu Gothic',linespacing=1.7)
fig.subplots_adjust(left=0,right=1,top=1,bottom=0)
fig.savefig(out/'experimental_setup_placeholder.png',dpi=220,facecolor='white')
