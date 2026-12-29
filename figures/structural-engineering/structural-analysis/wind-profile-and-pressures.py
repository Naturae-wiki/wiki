import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.2), width_ratios=[1, 1.25])
# Left: logarithmic mean profiles with 25 m/s at 10 m over open country (z0 = 0.05 m, and 0.3 m suburb)
z = np.concatenate([[1, 2, 3, 5, 7], np.arange(10, 101, 10)])
us = 25 * 0.4 / np.log(10 / 0.05)
us2 = us * (0.3 / 0.05) ** 0.07
for z0, u, ls, c, lab in ((0.05, us, "-", RED, "open country"), (0.3, us2, "--", BLUE, "suburb")):
    a.plot(u / 0.4 * np.log(np.maximum(z, 5 * z0) / z0), z, ls=ls, color=c)
    print(lab, "u*", u, "U60", u / 0.4 * np.log(60 / z0), "U10", u / 0.4 * np.log(10 / z0), "I60", 1 / np.log(60 / z0))
a.text(34.5, 42, "open\ncountry", color=RED)
a.text(18.5, 60, "suburb", color=BLUE)
a.set(xlim=(0, 46), ylim=(0, 100), xlabel="mean wind speed (m/s)", ylabel="height (m)", yticks=(0, 50, 100), xticks=(0, 10, 20, 30, 40))
# Right: plan of a building with pressure coefficients
b.add_patch(plt.Rectangle((0, 0), 20, 30, facecolor="0.88", edgecolor=INK, lw=1.5))
for y in (4, 11, 19, 26):
    arrow(b, (-8, y), (7.8, 0), color=RED)
    arrow(b, (20.2, y), (5, 0), color=BLUE)
for x in (4, 10, 16):
    arrow(b, (x, 30.2), (0, 7), color=BLUE)
    arrow(b, (x, -0.2), (0, -7), color=BLUE)
for y in (6, 15, 24):
    arrow(b, (-29, y), (9, 0), color=INK, lw=1)
b.text(-24.5, 27, "wind", ha="center")
b.text(-9, 15, "+0.8", color=RED, ha="right", va="center")
b.text(27, 15, "-0.5", color=BLUE, va="center")
b.text(18, 33, "-0.7", color=BLUE)
b.text(18, -5.5, "-0.7", color=BLUE)
b.text(10, 15, "plan\n20 m x 30 m", ha="center", va="center")
b.set(xlim=(-31, 36), ylim=(-9, 39))
bare(b)
fig.tight_layout(w_pad=1)
save(fig)
