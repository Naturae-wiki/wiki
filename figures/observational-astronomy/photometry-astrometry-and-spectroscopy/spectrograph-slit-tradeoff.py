"""Resolution against throughput for a slit spectrograph: an 8.2 m telescope, a 0.5 m collimated beam
and an R2 echelle in Littrow (R = 4 d_coll / (slit width x D)), with a Gaussian seeing disc of
0.8 arcsec FWHM. The fraction of starlight passing the slit is plotted against resolving power,
with a few slit widths marked. Used by
observational-astronomy/photometry-astrometry-and-spectroscopy/spectrograph-design."""
import sys
from math import erf, sqrt, pi
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, BLUE, RED, save

asec = pi / 180 / 3600
D, dcoll, fwhm = 8.2, 0.5, 0.8
sig = fwhm / 2.3548
phi = np.linspace(0.25, 2.0, 40)
R = 4 * dcoll / (phi * asec * D)
T = np.array([erf(p / (2 * sqrt(2) * sig)) for p in phi])

fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(R / 1e3, T, color=BLUE, lw=2)
for p in (0.4, 0.8, 1.2, 2.0):
    r = 4 * dcoll / (p * asec * D) / 1e3
    t = erf(p / (2 * sqrt(2) * sig))
    ax.plot(r, t, "o", color=RED, ms=6)
    ax.annotate(f"slit {p:g}″", (r, t), xytext=(8, 6), textcoords="offset points", fontsize=12, color=INK)
ax.set_xscale("log")
ax.set_xticks([25, 50, 100, 200])
ax.set_xticklabels(["25 000", "50 000", "100 000", "200 000"])
ax.minorticks_off()
ax.set_xlabel("resolving power R")
ax.set_ylabel("fraction of light through slit")
ax.set_ylim(0, 1.05)
ax.set_xlim(22, 240)
save(fig)
