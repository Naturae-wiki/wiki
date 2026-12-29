"""Brightness and degree of polarisation of light singly scattered by air molecules, against scattering angle.

Ideal Rayleigh scattering of unpolarised sunlight: relative brightness (1 + cos^2 theta) / 2 and degree of
linear polarisation sin^2 theta / (1 + cos^2 theta). Polarisation is complete at 90 degrees from the Sun;
real skies reach less because of multiple scattering, aerosols, ground reflection and molecular anisotropy.
Used by content/meteorology/applied-meteorology/sky-colour-and-atmospheric-scattering.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

th = np.linspace(0, 180, 61)
c = np.cos(np.radians(th))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(th, (1 + c**2) / 2, color=BLUE, lw=2, ls="--")
ax.plot(th, (1 - c**2) / (1 + c**2), color=RED, lw=2)
ax.text(30, 1.03, "relative brightness (dashed)", fontsize=12, color=INK)
ax.text(90, 0.12, "degree of polarisation (solid)", fontsize=12, color=INK, ha="center")
ax.set_xlim(0, 180)
ax.set_ylim(0, 1.12)
ax.set_xticks([0, 45, 90, 135, 180])
ax.set_yticks([0, 0.5, 1])
ax.set_xlabel("scattering angle from the Sun (degrees)")
save(fig)
