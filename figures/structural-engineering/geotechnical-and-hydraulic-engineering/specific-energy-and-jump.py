import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# q = 2.853 m2/s: specific energy curve and the hydraulic jump of the worked example
g, q = 9.81, 2.85344
yc = (q * q / g) ** (1 / 3)
y1, y2 = .54195, 1.5
E = lambda y: y + q * q / (2 * g * y * y)
fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.1), width_ratios=(1, 1.45))
y = np.geomspace(.36, 2.6, 34)
a.plot(E(y), y, color=BLUE)
a.plot([0, 2.6], [0, 2.6], color=INK, lw=1, ls=":")
a.text(1.38, 1.5, "E = y", ha="right")
a.plot(E(yc), yc, "s", color=INK)
a.text(E(yc) - .02, yc - .3, "critical", ha="right")
a.plot([E(y1), E(y2)], [y1, y2], "o", color=RED)
a.plot([E(y1), E(y1), E(y2)], [y1, y2, y2], color=RED, lw=1, ls="--")
a.text(E(y1) + .06, y1 + .04, "1", color=RED, weight="bold")
a.text(E(y2) - .06, y2 + .1, "2", color=RED, weight="bold", ha="right")
a.text(E(y1) + .05, 1.33, "ΔE", color=RED)
a.text(1.55, 2.35, "subcritical", ha="right")
a.text(2.62, .16, "supercritical", ha="right")
a.set(xlim=(0, 2.7), ylim=(0, 2.7), xlabel="specific energy E (m)", ylabel="depth y (m)", xticks=range(3), yticks=range(3))
a.set_aspect("equal")
# jump profile, same scale on both axes, roller length schematic
x = np.linspace(0, 1, 14)
prof = y1 + (y2 - y1) * np.sin(x * np.pi / 2) ** 1.2
X = np.concatenate([[-3], 9 * x, [12]])
Y = np.concatenate([[y1], prof, [y2]])
b.fill_between(X, 0, Y, color=BLUE, alpha=.2, lw=0)
b.plot(X, Y, color=BLUE)
b.plot([-3, 12], [0, 0], color=INK, lw=2)
b.plot([-3, 12], [E(y1), E(y1)], color=INK, lw=0.8, ls=":")
b.plot([-3, 0, 9, 12], [E(y1), E(y1), E(y2), E(y2)], color=RED, ls="--", lw=1.6)
b.text(4.5, 2.1, "energy line", color=RED, ha="center")
arrow(b, (-2.7, .27), (5.27 * .4, 0))
arrow(b, (9.6, .75), (1.90 * .4, 0))
b.text(-2.9, .75, "5.27 m/s")
b.text(12, .95, "1.90 m/s", ha="right")
b.text(-1.5, -.42, "0.54 m", ha="center")
b.text(10.5, -.42, "1.50 m", ha="center")
b.set(xlim=(-3.1, 12.1), ylim=(-.6, 2.5))
b.set_aspect(2)
b.axis("off")
fig.tight_layout()
save(fig)
