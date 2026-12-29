"""Left: plan-view sketch of a supercell. Right: wind and pressure deficit of a Rankine vortex, R = 75 m, V = 67 m/s."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9, 4.5), gridspec_kw=dict(width_ratios=[1.05, 1]))
# precipitation with a hook, km
o = np.array([(-5, -2.2), (-5.6, -.6), (-5.2, 1.5), (-3.6, 3.4), (0, 6), (6, 9.5), (13, 12), (17, 11), (16, 7.5), (10, 4.4), (4, 2.6),
              (1.0, 2.2), (-1.6, 1.8), (-3.0, .8), (-3.4, -.6), (-3.0, -2.0), (-1.8, -3.0), (-.4, -3.2), (-.3, -4.0), (-2.0, -4.1), (-3.8, -3.5)])
from matplotlib.path import Path as P
from matplotlib.patches import PathPatch
n = len(o); v = [(o[-1] + o[0]) / 2]; c = [P.MOVETO]
for i in range(n): v += [o[i], (o[i] + o[(i + 1) % n]) / 2]; c += [P.CURVE3, P.CURVE3]
ax.add_patch(PathPatch(P(v, c), fc=INK, alpha=.2, lw=0))
t = np.linspace(0, 2 * np.pi, 40)
ax.plot(3 * np.cos(t) - .1, 3 * np.sin(t) - .7, color=RED, lw=1.6, ls="--")
ax.text(3.2, -.6, "mesocyclone,\nmain updraught", fontsize=9, color=RED, va="center")
ax.plot([-.9], [-2.3], marker="v", ms=9, color=INK)
ax.annotate("tornado", xy=(-.9, -2.4), xytext=(-.6, -6.6), fontsize=9, ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=.8))
kw = dict(arrowstyle="-|>", lw=2.2)
ax.annotate("", xy=(1.9, -2.4), xytext=(7.5, -7), arrowprops=dict(color=RED, connectionstyle="arc3,rad=-.15", **kw)); ax.text(7.6, -7.4, "warm, moist inflow", fontsize=9)
ax.annotate("", xy=(-2.4, -5.4), xytext=(-7.6, 2.2), arrowprops=dict(color=BLUE, connectionstyle="arc3,rad=.3", **kw))
ax.text(-8.7, 3.4, "rear flank\ndowndraught", fontsize=9, color=BLUE, ha="center")
ax.text(8.6, 7.6, "forward flank\ndowndraught, rain", fontsize=9, ha="center", va="center")
ax.annotate("hook echo", xy=(-5, -1.8), xytext=(-11.8, -4.6), fontsize=9, arrowprops=dict(arrowstyle="-", color=INK, lw=.8))
ax.annotate("", xy=(-10, 12.4), xytext=(-10, 9.6), arrowprops=dict(color=INK, **kw)); ax.text(-9.4, 10.4, "N")
ax.plot([8, 18], [-10.6, -10.6], color=INK, lw=2); ax.text(13, -10.2, "about 10 km", ha="center", fontsize=9)
ax.set(xlim=(-13, 19), ylim=(-11.5, 13)); ax.set_aspect("equal"); ax.axis("off")
R, V, rho = 75, 1000 * 5 / 75, 1.1
r = np.r_[np.linspace(0, 75, 10), np.geomspace(80, 400, 24)]
w = np.where(r <= R, V * r / R, V * R / np.maximum(r, 1))
d = np.where(r <= R, rho * V**2 * (1 - r**2 / (2 * R**2)), rho * V**2 * R**2 / (2 * np.maximum(r, 1)**2)) / 100
bx.plot(r, w, color=RED, label="wind speed (m/s)")
bx.plot(r, d, color=BLUE, ls="--", label="pressure deficit (hPa)")
bx.axvline(R, color=INK, lw=.7, ls=":"); bx.text(82, 3, "core radius", fontsize=9)
bx.set(xlabel="distance from the axis (m)", xlim=(0, 400), ylim=(0, 85), xticks=[0, 100, 200, 300, 400], yticks=[0, 20, 40, 60])
bx.legend(loc="upper right", fontsize=9, frameon=False)
fig.tight_layout()
save(fig)
