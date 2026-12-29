"""Left: melt pool and heat-affected zone to scale. Right: temperature histories, line source on a half-space."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

Q, k, rc = 8e5, 41., 4.5e6
kap = k/rc
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.8, 4.2), gridspec_kw=dict(width_ratios=[1, 1.1], wspace=0.26))
th = np.linspace(np.pi, 2*np.pi, 50)
ax.fill([-15, 15, 15, -15], [0, 0, -15, -15], color="0.88", ec=INK, lw=1.2)
ax.fill(7.66*np.cos(th), 7.66*np.sin(th), color=OCHRE, alpha=0.45, ec=INK, lw=1.2)
ax.fill(5.30*np.cos(th), 5.30*np.sin(th), color=RED, ec=INK, lw=1.2, alpha=1, fc="#d9a79e")
ax.text(0, -2.4, "melted", ha="center", va="center", fontsize=11)
ax.annotate("heat-affected zone", (4.6, -4.6), (5.2, -10), ha="center", va="center", fontsize=11,
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
ax.text(-9.5, -13.2, "base metal", ha="center", fontsize=11)
arrow(ax, (0, 4.5), (0, -4.2), color=RED, lw=2.5)
ax.text(0.9, 2.2, "heat $q$ per unit length", fontsize=11)
ax.plot([9, 14], [-13.4, -13.4], color=INK, lw=2.5)
ax.text(11.5, -12.95, "5 mm", ha="center", fontsize=11)
bare(ax)
t = np.r_[np.linspace(0.03, 2, 26), np.linspace(2.3, 12, 18)]
for r, c, ls, lab, pos in ((5.30, RED, "-", "5.3 mm", (0.95, 1540)), (7.66, OCHRE, "--", "7.7 mm", (1.2, 550)), (12, BLUE, "-.", "12 mm", (3.2, 200))):
    T = 20 + Q/(2*np.pi*k*t)*np.exp(-(r*1e-3)**2/(4*kap*t))
    bx.plot(t, T, color=c, ls=ls)
    bx.text(*pos, lab, color=c, fontsize=11, ha="left")
for T in (800, 500):
    bx.axhline(T, color=INK, lw=0.7, ls=":")
    bx.text(12, T + 15, f"{T} °C", ha="right", fontsize=10)
bx.set_xlabel("time after the arc passes (s)")
bx.set_ylabel("temperature (°C)")
bx.set_xlim(0, 12)
bx.set_xticks([0, 3, 6, 9, 12])
bx.set_ylim(0, 1700)
bx.set_yticks([0, 500, 1000, 1500])
save(fig)
