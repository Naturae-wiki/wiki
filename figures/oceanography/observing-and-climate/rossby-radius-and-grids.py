"""Internal Rossby radius of a two-layer ocean against latitude, and twice the spacing of three grids."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

c1 = np.sqrt(9.81 * 2 / 1028 * 500 * 3500 / 4000)
lat = np.linspace(4, 80, 90)
radius = c1 / (2 * 7.2921e-5 * np.sin(np.radians(lat))) / 1e3
fig, a = plt.subplots(figsize=(6.4, 3.9))
a.semilogy(lat, radius, color=BLUE, lw=2.6)
for n, lab, c in ((1, "1° grid", RED), (4, "1/4° grid", OCHRE), (12, "1/12° grid", GREEN)):
    y = 2 * 111.2 / n
    a.axhline(y, color=c, ls="--", lw=1.5)
    a.text(80, y * 1.05, lab, color=c, ha="right", va="bottom" if n < 12 else "top") if n < 12 else \
        a.text(80, y * 0.93, lab, color=c, ha="right", va="top")
a.text(24, 82, "Rossby radius", color=BLUE)
a.set_yticks([10, 20, 50, 100, 200], ["10", "20", "50", "100", "200"])
a.minorticks_off()
a.set_ylim(10, 330)
a.set_xlim(0, 80)
a.set_xlabel("latitude (degrees)")
a.set_ylabel("length (km)")
fig.tight_layout()
save(fig)
