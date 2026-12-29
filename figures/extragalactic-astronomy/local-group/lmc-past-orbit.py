"""Past distance of the Large Magellanic Cloud from the Milky Way for three total masses of the Galaxy.
Halo with 4e11 solar masses inside 50 kpc and a flat rotation curve, cut where the total mass is reached;
present velocity 70 km/s outwards and 310 km/s sideways at 50 kpc. The Cloud is a test particle.
Used by the page magellanic-clouds."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

G, k = 4.30092e-6, 1.0227
vc2 = G * 4e11 / 50


def past(M, tmax=6.0, dt=0.001):
    rt, L = G * M / vc2, 50 * 310.0
    f = lambda r: L * L / r**3 - (vc2 / r if r < rt else G * M / r**2)
    r, v, out = 50.0, -70.0, [(0, 50.0)]
    for i in range(1, int(tmax / dt) + 1):
        v += f(r) * k * dt / 2; r += v * k * dt; v += f(r) * k * dt / 2
        if i % 60 == 0:
            out.append((-i * dt, r))
    return np.array(out).T


fig, ax = plt.subplots(figsize=(6.4, 3.9))
for M, c, ls in ((0.8e12, BLUE, "-"), (1.0e12, RED, "--"), (1.2e12, OCHRE, ":")):
    ax.plot(*past(M), color=c, ls=ls)
ax.text(-3.6, 385, "0.8", color=BLUE, ha="center")
ax.text(-2.7, 262, "1.0", color=RED, ha="center")
ax.text(-1.75, 168, "1.2", color=OCHRE, ha="center")
ax.text(-5.9, 440, "Milky Way mass in million million Suns", color=INK)
ax.plot([0], [50], "o", color=INK, clip_on=False)
ax.text(-0.12, 18, "today", ha="right")
ax.set_xlim(-6, 0); ax.set_ylim(0, 470)
ax.set_xticks([-6, -4, -2, 0]); ax.set_yticks([0, 100, 200, 300, 400])
ax.set_xlabel("time (Gyr)"); ax.set_ylabel("distance (kpc)")
save(fig)
