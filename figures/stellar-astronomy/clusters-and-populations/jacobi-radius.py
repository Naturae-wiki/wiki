"""Tidal (Jacobi) radius of a star cluster in the solar neighbourhood, r_J = (G M / 4A(A-B))^(1/3)
with Oort constants A = 15.3 and B = -11.9 km/s/kpc, compared with the ranges of size and mass of
open clusters and OB associations from OpenStax Astronomy 2e (diameters under 30 ly and 100-500 ly).
Used by content/stellar-astronomy/clusters-and-populations/open-clusters.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, GREEN, BLUE, save
from matplotlib.patches import Rectangle

G, A, B = 4.30e-3, 15.3e-3, -11.9e-3          # pc (km/s)^2/Msun ; km/s/pc
M = np.logspace(1, 4.5, 20)
rJ = (G * M / (4 * A * (A - B))) ** (1 / 3)
ly = 0.3066                                   # pc per light-year
fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.loglog(M, rJ, color=INK, lw=2)
ax.text(1.2e3, 30, "tidal radius", fontsize=12, rotation=13)
ax.add_patch(Rectangle((1e2, 0.5), 9e2, 15 * ly - 0.5, fc=GREEN, alpha=0.25, ec=GREEN, hatch="//"))
ax.text(1.15e2, 1.6, "open clusters\n(bound)", fontsize=12)
ax.add_patch(Rectangle((1e2, 50 * ly), 9e2, 200 * ly, fc=BLUE, alpha=0.25, ec=BLUE))
ax.text(1.15e2, 35, "OB associations\n(unbound)", fontsize=12)
ax.set_xlabel("cluster mass (solar masses)")
ax.set_ylabel("radius (pc)")
ax.set_ylim(0.4, 150)
save(fig)
