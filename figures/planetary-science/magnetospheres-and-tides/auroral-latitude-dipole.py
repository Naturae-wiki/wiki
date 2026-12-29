"""Latitude at which a dipole field line crosses the planet's surface, cos^2(lat) = 1/L, against
the equatorial distance L of the field line in planetary radii. Marked: L = 6.55 (Earth's auroral
oval near 67 degrees, the page's worked example).
Used by content/planetary-science/magnetospheres-and-tides/planetary-aurorae.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

L = np.geomspace(1.05, 60, 40)
lat = np.degrees(np.arccos(np.sqrt(1 / L)))
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.semilogx(L, lat, color=BLUE, lw=2)
for Lm, txt, dy in [(6.55, "Earth oval, L = 6.55", -14)]:
    y = np.degrees(np.arccos(np.sqrt(1 / Lm)))
    ax.plot([Lm], [y], "o", color=RED if dy < 0 else INK)
    ax.annotate(txt, (Lm, y), xytext=(Lm * 1.6, y + dy), fontsize=12,
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.set_xlabel("equatorial distance of field line L (planetary radii)")
ax.set_ylabel("footprint latitude (degrees)")
ax.set_xticks([1, 2, 5, 10, 20, 50]); ax.set_xticklabels(["1", "2", "5", "10", "20", "50"])
ax.set_yticks([0, 30, 60, 90]); ax.set_ylim(0, 92)
save(fig)
