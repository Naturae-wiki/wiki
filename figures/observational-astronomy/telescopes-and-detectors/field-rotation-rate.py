"""Field rotation rate of an altazimuth telescope against hour angle, at latitude 30 degrees north.

Computed from the page's formula, rate = omega cos(latitude) cos(A) / cos(h), with altitude h and
azimuth A from the hour angle and declination. Stars passing close to the zenith (declination 28 degrees)
need very fast derotation near the meridian; at declination -20 degrees the rate stays small.
Used by content/observational-astronomy/telescopes-and-detectors/telescope-mounts-and-tracking.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

W = 360 / 86164.1 * 60  # sidereal rate, degrees per minute
phi = np.radians(30)
H = np.radians(np.linspace(-60, 60, 41))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for dec, col, ls, ty in ((28, RED, "-", (1.7, 3.2)), (0, BLUE, "--", (1.7, 0.75)), (-20, GREEN, ":", (-4, 0.42))):
    d = np.radians(dec)
    sinh = np.sin(phi) * np.sin(d) + np.cos(phi) * np.cos(d) * np.cos(H)
    h = np.arcsin(sinh)
    cosA = (np.sin(d) - np.sin(phi) * sinh) / (np.cos(phi) * np.cos(h))
    ax.plot(np.degrees(H) / 15, np.abs(W * np.cos(phi) * cosA / np.cos(h)), ls, color=col, lw=2.2)
    ax.text(ty[0], ty[1], f"declination {dec}°", color=col, fontsize=12)
ax.set_yscale("log"); ax.minorticks_off()
ax.set_yticks([0.1, 1, 10]); ax.set_yticklabels(["0.1", "1", "10"])
ax.set_xticks([-4, -2, 0, 2, 4])
ax.set_xlabel("hour angle (hours)")
ax.set_ylabel("field rotation (degrees per minute)")
save(fig)
