"""Van Genuchten retention curves for three illustrative soils.
Used by hydrology/surface-water/soil-moisture-and-the-unsaturated-zone."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

SOILS = (("sand", 0.045, 0.43, 14.5, 2.68, OCHRE, "-"), ("loam", 0.08, 0.43, 3.6, 1.56, GREEN, "--"),
         ("clay loam", 0.095, 0.41, 1.9, 1.31, BLUE, "-."))
s = np.logspace(-1, 3.6, 110)  # suction, kPa
fig, ax = plt.subplots(figsize=(6.6, 4.1))
for name, r, t, a, n, c, ls in SOILS:
    ax.plot(s, r + (t - r) / (1 + (a * s / 9.81) ** n) ** (1 - 1 / n), color=c, ls=ls, lw=2.4, label=name)
for x, lab in ((33, "field capacity"), (1500, "wilting point")):
    ax.axvline(x, color=INK, lw=1, ls=":")
    ax.text(x * 1.12, 0.445, lab, rotation=90, ha="left", va="top")
ax.set_xscale("log")
ax.set_xlabel("suction (kPa)")
ax.set_ylabel("volumetric water content $\\theta$")
ax.set_xlim(0.1, 4000)
ax.set_ylim(0, 0.46)
ax.legend(frameon=False, loc="lower left")
save(fig)
