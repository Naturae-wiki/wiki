"""Circular speed against radius in the centre of an illustrative galaxy: a Plummer
bulge of 2e10 solar masses with scale radius 300 pc, with and without a central black hole
of 1e8 solar masses. Inside a few tens of parsecs the black hole makes the speed rise as r^(-1/2).
Used by extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/
supermassive-black-holes-in-galaxy-centres."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

G = 4.301e-3                       # pc (km/s)^2 per solar mass
r = np.logspace(-1, 3.3, 28)       # pc
Mb, a, Mbh = 2e10, 300.0, 1e8
v_star = np.sqrt(G * Mb * r**2 / (r**2 + a**2)**1.5)
v_all = np.sqrt(v_star**2 + G * Mbh / r)
fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.loglog(r, v_all, color=RED, lw=2.2)
ax.loglog(r, v_star, color=BLUE, lw=2, ls="--")
ax.text(0.13, 150, "stars and black hole", color=RED, fontsize=12)
ax.text(1.4, 0.45, "stars only", color=BLUE, fontsize=12)
ax.axvline(52, color=INK, lw=1, ls=":")
ax.text(60, 0.5, "52 pc: stellar mass\ninside = black hole mass", fontsize=12, color=INK)
ax.set_xlim(0.1, 2000); ax.set_ylim(0.1, 3000)
ax.set_xticks([0.1, 1, 10, 100, 1000]); ax.set_xticklabels(["0.1", "1", "10", "100", "1000"])
ax.set_yticks([0.1, 1, 10, 100, 1000]); ax.set_yticklabels(["0.1", "1", "10", "100", "1000"])
ax.set_xlabel("radius (pc)"); ax.set_ylabel("circular speed (km/s)")
ax.minorticks_off()
save(fig)
