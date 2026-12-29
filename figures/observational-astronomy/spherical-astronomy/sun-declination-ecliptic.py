"""Declination of the Sun and the difference between its right ascension and ecliptic longitude,
both as functions of ecliptic longitude, computed from the rotation by the obliquity 23.44 deg.
Used by observational-astronomy/spherical-astronomy/ecliptic-and-the-annual-motion-of-the-sun."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

eps = np.radians(23.44)
lam = np.radians(np.linspace(0, 360, 37))
dec = np.degrees(np.arcsin(np.sin(eps) * np.sin(lam)))
ra = np.degrees(np.arctan2(np.cos(eps) * np.sin(lam), np.cos(lam))) % 360
diff = (ra - np.degrees(lam) + 180) % 360 - 180

fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.plot(np.degrees(lam), dec, color=BLUE, lw=2)
ax.plot(np.degrees(lam), diff, color=RED, lw=2, ls="--")
ax.axhline(0, color=INK, lw=0.8)
ax.text(200, 15, "declination (solid)", color=BLUE, fontsize=11, ha="left")
ax.text(5, -11, "RA minus longitude (dashed)", color=RED, fontsize=11, ha="left")
for x, s in [(0, "March\nequinox"), (90, "June\nsolstice"), (180, "September\nequinox"), (270, "December\nsolstice")]:
    ax.text(x, -33, s, fontsize=11, ha="center", va="top")
ax.set_xlim(-10, 370)
ax.set_ylim(-28, 28)
ax.set_xticks([0, 90, 180, 270, 360])
ax.set_yticks([-23.44, 0, 23.44])
ax.set_yticklabels(["-23.4", "0", "+23.4"])
ax.set_xlabel("ecliptic longitude of the Sun (degrees)", labelpad=34)
ax.set_ylabel("angle (degrees)")
fig.subplots_adjust(bottom=0.3)
save(fig)
