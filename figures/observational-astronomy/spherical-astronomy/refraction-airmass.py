"""Left: atmospheric refraction R = (n0 - 1) tan z for n0 = 1.000293, plane-parallel layers.
Right: airmass against zenith angle, sec z (plane-parallel) and a homogeneous spherical shell
of thickness H = RT/(Mg) = 8.4 km for T = 288 K, compared with an Earth radius of 6371 km.
Used by content/observational-astronomy/spherical-astronomy/atmospheric-refraction-and-extinction.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

z = np.linspace(0, 90, 46)
zr = np.radians(z)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 3.4))
a1.plot(z[z <= 80], 2.93e-4 * np.tan(zr[z <= 80]) * 206265 / 60, color=RED, lw=2)
a1.set_xlabel("apparent zenith angle (degrees)")
a1.set_ylabel("refraction (arcmin)")
a1.set_xticks([0, 30, 60, 90]); a1.set_yticks([0, 2, 4, 6])
a1.set_xlim(0, 90)
H = 8.314 * 288 / (0.029 * 9.81) / 1000
r = 6371 / H
a2.plot(z[z <= 88], 1 / np.cos(zr[z <= 88]), color=INK, lw=2, ls="--", label="sec z, flat layers")
a2.plot(z, np.sqrt((r * np.cos(zr)) ** 2 + 2 * r + 1) - r * np.cos(zr), color=BLUE, lw=2, label="spherical shell")
a2.set_xlabel("zenith angle (degrees)")
a2.set_ylabel("airmass")
a2.set_xlim(0, 90); a2.set_ylim(0, 42)
a2.set_xticks([0, 30, 60, 90]); a2.set_yticks([0, 10, 20, 30, 40])
a2.legend(loc="upper left", fontsize=10, frameon=False)
fig.tight_layout()
save(fig)
