"""Hawaiian-Emperor chain: map positions and age against distance along the chain."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# name, latitude, longitude (degrees east), age in Ma; positions rounded
P = [("Kilauea", 19.4, 204.7, 0), ("Kauai", 22.1, 200.5, 5.1), ("Midway", 28.2, 182.6, 27.7),
     ("bend", 32.1, 172.3, 47), ("Detroit", 51.5, 167.6, 81)]


def gc(p, q):
    a, b, l, m = np.radians([p[1], q[1], p[2], q[2]])
    return 6371 * np.arccos(np.sin(a) * np.sin(b) + np.cos(a) * np.cos(b) * np.cos(l - m))


d = np.concatenate([[0], np.cumsum([gc(p, q) for p, q in zip(P, P[1:])])])
age = np.array([p[3] for p in P])
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.2), gridspec_kw=dict(wspace=0.42))
lon, lat = [p[2] for p in P], [p[1] for p in P]
a.plot(lon, lat, "-", color=INK, lw=1)
a.plot(lon[1:], lat[1:], "o", color=BLUE)
a.plot(lon[0], lat[0], "^", color=RED, ms=10)
for p, dx, dy, ha in zip(P, (-1, -1, 1, 1.5, 2), (-3.4, -2.4, 1.8, 1.8, 0), ("center", "right", "left", "left", "left")):
    a.text(p[2] + dx, p[1] + dy, p[0] + (f", {p[3]:g} Ma" if p[3] else ", active"), fontsize=9, ha=ha, va="center")
arrow(a, (195, 41), (-7.5, 4.6), OCHRE, 2)
a.text(196, 40.5, "plate\nmotion", fontsize=9, va="center")
a.set_xlim(158, 211)
a.set_ylim(13, 56)
a.set_aspect(1 / np.cos(np.radians(35)))
a.set_xticks([160, 180, 200], ["160° E", "180°", "160° W"])
a.set_yticks([20, 40], ["20° N", "40° N"])
b.plot([0, 60], [0, 60 * 88], "--", color=RED, lw=1.4)
b.text(42, 4550, "88 mm/yr", color=RED, fontsize=9, ha="right")
b.plot(age, d, "o", color=BLUE)
for p, x, y, dx, dy, ha in zip(P[1:], age[1:], d[1:], (3, 3, 3, -2), (-120, -200, -150, 250), ("left", "left", "left", "right")):
    b.text(x + dx, y + dy, p[0], fontsize=9, ha=ha, va="center")
b.set_xlim(0, 90)
b.set_ylim(0, 6500)
b.set_xlabel("age (Ma)")
b.set_ylabel("distance along chain (km)")
b.set_xticks([0, 40, 80])
b.set_yticks([0, 3000, 6000])
print(np.round(d), np.round(d[1:] / age[1:], 1), (d[4] - d[3]) / 34)
save(fig)
