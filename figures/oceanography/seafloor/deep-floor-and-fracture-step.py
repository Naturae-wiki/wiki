import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.7), constrained_layout=True, width_ratios=[1.4, 1])
# schematic: x in arbitrary units, depth in km
pts = [(0, 5.0), (3, 4.6), (4.5, 5.05), (6, 4.65), (7.5, 5.15), (9, 4.75), (10.5, 5.2),
       (13, 5.3), (15, 3.6), (17, 5.35), (20, 5.4), (22.3, 1.6), (25.2, 1.6), (27.5, 5.5),
       (33, 5.75), (39, 9.4), (41, 6.3), (43, 4.5)]
x, z = np.array(pts).T
fill = 5.0
a.fill_between([-12, 45], 0, 10.5, color=BLUE, alpha=.10, lw=0)
# plain on the left: rough basement buried by flat sediment
bx = np.array([-12, -10.5, -9, -7.5, -6, -4.5, -3, -1.5, 0])
bz = np.array([6.0, 5.4, 6.1, 5.5, 6.0, 5.35, 5.9, 5.3, 5.0])
a.fill_between(bx, 5.0, bz, color=OCHRE, alpha=.7, lw=0)
X = np.concatenate([bx, x[1:]]); Z = np.concatenate([bz, z[1:]])
a.fill_between(X, Z, 10.5, color="#b9b3aa", lw=0)
a.plot(X, Z, color=INK, lw=1.4)
a.plot([-12, 0], [5, 5], color=INK, lw=1.4)
a.plot([-12, 45], [0, 0], color=BLUE, lw=1.4)
for t, u, v in (("plain", -6, 4.6), ("hills", 6, 4.2), ("seamount", 14.6, 3.2), ("guyot", 23.7, 1.25), ("trench", 36.2, 9.9)):
    a.text(u, v, t, ha="center", va="bottom" if t != "trench" else "center", fontsize=9)
a.set(xlim=(-12, 43), ylim=(10.5, -.4), ylabel="depth (km)", xlabel="distance (not to scale)")
a.set_xticks([])

t = np.linspace(0, 100, 180)
for D, c, ls in ((20, RED, "--"), (10, BLUE, "-")):
    b.plot(t, 350 * (np.sqrt(t + D) - np.sqrt(t)), color=c, ls=ls, label=f"{D} Myr older")
b.plot([0, 40], [350 * 10**.5, 350 * (50**.5 - 40**.5)], "o", color=BLUE, ms=5, clip_on=False)
b.set(xlabel="age of the younger side (Myr)", ylabel="step in depth (m)", xlim=(0, 100), ylim=(0, 1650))
b.legend(frameon=False, fontsize=9)
save(fig)
