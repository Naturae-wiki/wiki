"""Daily mean top-of-atmosphere insolation against latitude at the June solstice, the
equinoxes and the December solstice, computed from the zenith-angle formula with
S = 1368 W/m^2, obliquity 23.44 degrees and eccentricity 0.017.
Used by content/observational-astronomy/spherical-astronomy/seasons.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

S, e = 1368.0, 0.017
phi = np.radians(np.linspace(-90, 90, 61))


def daily(dec, dist2):
    d = np.radians(dec)
    h0 = np.arccos(np.clip(-np.tan(phi) * np.tan(d), -1, 1))
    return S / np.pi * dist2 * (h0 * np.sin(phi) * np.sin(d) + np.cos(phi) * np.cos(d) * np.sin(h0))


fig, ax = plt.subplots(figsize=(6.4, 3.8))
lat = np.degrees(phi)
ax.plot(lat, daily(23.44, 1 / (1 + e) ** 2), color=RED, lw=2, label="June solstice (aphelion near)")
ax.plot(lat, daily(0.0, 1.0), color=GREEN, lw=2, ls="--", label="equinoxes")
ax.plot(lat, daily(-23.44, 1 / (1 - e) ** 2), color=BLUE, lw=2, ls=":", label="December solstice (perihelion near)")
ax.set_xlim(-90, 90)
ax.set_ylim(0, 800)
ax.set_xticks([-90, -45, 0, 45, 90])
ax.set_yticks([0, 200, 400, 600, 800])
ax.set_xlabel("latitude (degrees, north positive)")
ax.set_ylabel("daily mean insolation (W/m²)")
ax.legend(loc="upper center", fontsize=10, frameon=False)
save(fig)
