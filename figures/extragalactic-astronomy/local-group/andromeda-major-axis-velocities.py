"""Line-of-sight velocities expected along the major axis of Andromeda: rotation at 250 km/s, inclination
77 degrees, systemic velocity -300 km/s, flat from 10 to 40 kpc. Used by the page andromeda-galaxy."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

A = 250 * np.sin(np.radians(77))
fig, ax = plt.subplots(figsize=(6.4, 3.9))
ax.plot([-40, -10], [-300 - A] * 2, color=BLUE, lw=3)
ax.plot([10, 40], [-300 + A] * 2, color=RED, lw=3)
ax.plot([-10, 10], [-300 - A, -300 + A], color=INK, ls=":", lw=1.5)
ax.axhline(-300, color=GREEN, ls="--", lw=1.2)
ax.axhline(0, color=INK, lw=0.9)
ax.text(-40, -575, "approaching side: \u2212544 km/s", color=BLUE, va="top")
ax.text(40, -80, "other side: \u221256 km/s", color=RED, ha="right", va="top")
ax.text(-40, -290, "centre: \u2212300 km/s", color=GREEN, va="bottom")
ax.text(-40, 12, "no Doppler shift", color=INK, va="bottom")
ax.set_xlim(-42, 42); ax.set_ylim(-650, 80)
ax.set_xticks([-40, -20, 0, 20, 40]); ax.set_yticks([-600, -400, -200, 0])
ax.set_xlabel("position along the major axis (kpc)"); ax.set_ylabel("velocity from the Sun (km/s)")
save(fig)
