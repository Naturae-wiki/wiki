import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

lon0, lat0 = np.radians(40), np.radians(22)
c = np.array([np.cos(lat0) * np.cos(lon0), np.cos(lat0) * np.sin(lon0), np.sin(lat0)])
e1 = np.array([-np.sin(lon0), np.cos(lon0), 0])
e2 = np.cross(c, e1)

def view(lon, lat):
    """Projected points of the unit sphere, NaN on the far side."""
    lon, lat = np.broadcast_arrays(lon, lat)
    p = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)])
    x, y = e1 @ p, e2 @ p
    hid = c @ p < 0
    return np.where(hid, np.nan, x), np.where(hid, np.nan, y)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.4, 3.5))
s = np.linspace(0, 2 * np.pi, 121)
ax.plot(np.cos(s), np.sin(s), color=INK, lw=1.2)
for lat in range(-60, 61, 30):
    ax.plot(*view(s, np.radians(lat)), color=INK, lw=1.3 if lat == 0 else 0.5, alpha=0.8)
q = np.linspace(-np.pi / 2, np.pi / 2, 61)
for lon in range(0, 360, 30):
    ax.plot(*view(np.radians(lon), q), color=INK, lw=0.5, alpha=0.8)
lat = np.linspace(0, np.pi / 3, 60)
lon = np.arctanh(np.sin(lat))          # integral of d(lat)/cos(lat)
x, y = view(lon, lat)
ax.plot(x, y, color=RED, lw=2.4)
ax.plot(x[[0, -1]], y[[0, -1]], "o", color=RED, ms=4)
bare(ax)
bx.plot(np.degrees(lon), np.degrees(lat), color=RED, lw=2.4)
bx.plot(np.degrees(lon[[0, -1]]), np.degrees(lat[[0, -1]]), "o", color=RED, ms=4)
bx.plot([0, 60], [0, 60], color=INK, lw=0.9, ls="--")
bx.text(38, 45, r"$45^\circ$ line", ha="right", color=INK)
bx.set_xlim(0, 90); bx.set_ylim(0, 75)
bx.set_xticks([0, 30, 60, 90]); bx.set_yticks([0, 30, 60])
bx.set_aspect("equal")
bx.set_xlabel("longitude (degrees)"); bx.set_ylabel("latitude (degrees)")
fig.tight_layout()
save(fig)
