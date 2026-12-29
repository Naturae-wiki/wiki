import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

from matplotlib.patches import Rectangle

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.2), gridspec_kw=dict(width_ratios=[1, 1.15]))

# Left: section of a Hall thruster through its axis (schematic)
for s in (1, -1):
    a.add_patch(Rectangle((0, min(s * 1.0, s * 2.0)), 2.6, 1.0, fc="#efe6d6", ec=INK, lw=1))
    a.add_patch(Rectangle((-0.12, min(s * 1.1, s * 1.9)), 0.24, 0.8, fc=INK))
    for x in (1.85, 2.48):
        arrow(a, (x, s * 1.02), (0, s * 0.96), BLUE, 1.2)
    arrow(a, (0.6, s * 1.5), (1.0, 0), INK, 1.4)
    arrow(a, (2.75, s * 1.5), (1.5, 0), RED, 2.2)
a.add_patch(Rectangle((0, -0.93), 2.6, 1.86, fc="#d8d3cc", ec="none"))
a.plot([-0.4, 4.4], [0, 0], color=INK, lw=0.9, ls="-.")
# Hall current: out of the page above, into the page below
a.plot(2.16, 1.5, "o", ms=11, mfc="white", mec=OCHRE, mew=1.8)
a.plot(2.16, 1.5, "o", ms=3, color=OCHRE)
a.plot(2.16, -1.5, "o", ms=11, mfc="white", mec=OCHRE, mew=1.8)
a.plot(2.16, -1.5, "x", ms=5, color=OCHRE, mew=1.8)
a.text(1.0, 1.65, "$E$", ha="center")
a.text(2.3, 2.12, "$B$", ha="center", color=BLUE)
a.text(3.5, 1.68, "ions", ha="center", color=RED)
a.text(-0.25, 1.5, "anode", ha="right", va="center")
a.text(1.3, 0.4, "magnet", ha="center", va="center")
a.plot(3.0, 2.45, "s", ms=9, color=INK)
a.text(3.25, 2.45, "cathode", va="center")
a.text(3.5, -0.75, "electron\ndrift", ha="center", va="center", color=OCHRE)
a.set_xlim(-1.4, 4.7)
a.set_ylim(-2.3, 2.8)
bare(a)

# Right: payload fraction against exhaust speed
dv, eta, alpha = 4.65e3, 0.6, 0.02
c = np.linspace(2.5e3, 80e3, 50)
for days, col, ls in ((400, BLUE, "-"), (200, INK, "-"), (100, RED, "--"), (50, OCHRE, "-.")):
    vc2 = 2 * eta * days * 86400 / alpha
    f = lambda c: np.exp(-dv / c) - (1 - np.exp(-dv / c)) * c**2 / vc2
    y = f(c)
    b.plot(c[y > 0] / 1e3, 100 * y[y > 0], color=col, ls=ls)
    cc = np.linspace(5e3, 80e3, 7501)
    k = f(cc).argmax()
    b.plot(cc[k] / 1e3, 100 * f(cc[k]), "o", color=col, ms=5)
    xl = {400: 62, 200: 62, 100: 51, 50: 33.5}[days]
    b.text(xl, 100 * f(xl * 1e3) + 2.5, f"{days} days", color=col)
b.set_xlim(0, 80)
b.set_ylim(0, 100)
b.set_xticks([0, 20, 40, 60, 80])
b.set_yticks([0, 50, 100])
b.set_xlabel("exhaust speed (km/s)")
b.set_ylabel("payload (%)")
fig.tight_layout()
save(fig)
