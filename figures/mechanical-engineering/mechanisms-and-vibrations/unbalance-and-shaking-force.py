"""Left: rotor with static and with couple unbalance. Right: inertia force of one piston and of an inline four."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig = plt.figure(figsize=(9.6, 4.6))
gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.35], wspace=0.22, hspace=0.12)


def rotor(ax, masses, title):
    ax.fill([1, 5, 5, 1], [-1, -1, 1, 1], color=BLUE, alpha=0.15, lw=0)
    ax.plot([1, 5, 5, 1, 1], [-1, -1, 1, 1, -1], color=INK, lw=1.5)
    ax.plot([-0.2, 6.2], [0, 0], color=INK, lw=0.9, ls="-.")
    for a, b in ((0, 1), (5, 6)):
        ax.plot([a, b], [0.12, 0.12], color=INK, lw=1.2)
        ax.plot([a, b], [-0.12, -0.12], color=INK, lw=1.2)
    for x in (0.4, 5.6):
        ax.plot([x], [-0.32], "^", color=INK, ms=9)
    for x, s in masses:
        ax.plot([x], [0.8*s], "o", color=RED, ms=9)
        arrow(ax, (x, 1.0*s), (0, 0.8*s), color=RED)
    ax.set_title(title, fontsize=11)
    ax.set_xlim(-0.3, 6.3)
    ax.set_ylim(-2, 2)
    bare(ax)


rotor(fig.add_subplot(gs[0, 0]), [(3, 1)], "static: net force")
rotor(fig.add_subplot(gs[1, 0]), [(1.7, 1), (4.3, -1)], "couple: net moment, no net force")
ax = fig.add_subplot(gs[:, 1])
r, l, m, w = 0.043, 0.140, 0.50, 6000*2*np.pi/60
P, lam = m*r*w**2/1000, r/l
t = np.linspace(0, 360, 91)
th = np.radians(t)
ax.plot(t, P*(np.cos(th) + lam*np.cos(2*th)), color=BLUE, label="one cylinder")
ax.plot(t, 4*P*lam*np.cos(2*th), color=RED, ls="--", label="inline four")
ax.axhline(0, color=INK, lw=0.8)
ax.set_xticks([0, 90, 180, 270, 360])
ax.set_yticks([-10, -5, 0, 5, 10])
ax.set_xlim(0, 360)
ax.set_ylim(-12, 15.5)
ax.set_xlabel("crank angle (degrees)")
ax.set_ylabel("force on the frame (kN)")
ax.legend(loc="upper center", ncol=2)
save(fig)
