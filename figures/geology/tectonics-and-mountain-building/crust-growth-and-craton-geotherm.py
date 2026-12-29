import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.9))
fig.subplots_adjust(wspace=.35)
# left: volume of continental crust (percent of today's) in three published views; points joined by lines
a.plot([3.5, 3.0, 2.5, 0], [0, 20, 80, 100], "-o", color=RED, ms=5)
a.plot([3.7, 3.0, 2.6, 0], [10, 25, 60, 100], "--s", color=BLUE, ms=5)
a.plot([4.0, 0], [100, 100], ":", color=INK)
a.text(2.45, 84, "A", color=RED, fontsize=13, ha="center")
a.text(2.2, 57, "B", color=BLUE, fontsize=13)
a.text(3.9, 103, "steady state", fontsize=10)
a.set_xlim(4.1, 0); a.set_ylim(0, 112)
a.set_xticks([4, 3, 2, 1, 0]); a.set_yticks([0, 50, 100])
a.set_xlabel("age / Ga"); a.set_ylabel("crust / % of present volume")
# right: steady conductive geotherms, crustal heating 1.25 uW/m3 in the top 20 km, k = 3 W/(m K)
k, A, D = 3., 1.25e-6, 20e3
for qm, c, ls, zb, lab, pos in ((15e-3, BLUE, "-", 243.33e3, "craton", (560, 150)), (40e-3, RED, "--", 91.25e3, "young belt", (640, 26))):
    z = np.concatenate([np.linspace(0, D, 9), [zb, 300e3]])
    T = np.where(z < D, (qm + A * D) * z / k - A * z**2 / (2 * k), qm * z / k + A * D**2 / (2 * k))
    T = np.minimum(T, 1300)
    b.plot(T, z / 1e3, color=c, ls=ls)
    b.plot(1300, zb / 1e3, "o", color=c)
    b.text(*pos, lab, color=c, ha="right" if c == BLUE else "left")
b.axhline(40, color=INK, lw=.8, ls=":")
b.text(1270, 49, "base of crust", fontsize=9, va="center", ha="right")
b.set_xlim(0, 1500); b.set_ylim(300, 0)
b.set_xticks([0, 500, 1000, 1300]); b.set_yticks([0, 100, 200, 300])
b.set_xlabel("temperature / °C"); b.set_ylabel("depth / km")
save(fig)
