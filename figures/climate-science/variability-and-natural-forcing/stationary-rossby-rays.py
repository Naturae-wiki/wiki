import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Stationary Rossby rays in solid-body superrotation (U = 15 m/s at the equator): great circles
Om, a, U0 = 7.292e-5, 6.371e6, 15.0
w = U0 / a
Ks = np.sqrt(2 * (Om + w) / w)          # stationary wavenumber at the equator, in units of 1/a
fig, ax = plt.subplots(figsize=(7.4, 4))
lon = np.linspace(0, 180, 120)
for m, c in ((2, INK), (4, RED), (6, BLUE)):
    pt = np.arccos(m / Ks)              # turning latitude
    lat = np.degrees(np.arctan(np.tan(pt) * np.sin(np.radians(lon))))
    ax.plot(lon, lat, color=c)
    ax.text(90, np.degrees(pt) + 2, f"$m={m}$", color=c, ha="center")
ax.plot([0], [0], "o", color=OCHRE, ms=9, clip_on=False, zorder=5)
ax.text(12, 3.5, "tropical heating", color=OCHRE)
ax.set_xlabel("degrees of longitude east of the source")
ax.set_ylabel("latitude (degrees)")
ax.set_xlim(0, 180)
ax.set_ylim(0, 90)
ax.set_xticks(range(0, 181, 30))
ax.set_yticks(range(0, 91, 15))
save(fig)
