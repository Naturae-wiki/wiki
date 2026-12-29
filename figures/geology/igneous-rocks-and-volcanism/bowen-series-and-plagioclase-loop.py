"""Bowen series as a scheme, and the plagioclase melting loop for ideal solutions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

R = 8.314
TA, TB = 1553 + 273.15, 1118 + 273.15   # melting points of anorthite and albite, K
HA, HB = 133e3, 62.8e3                  # enthalpies of fusion, J/mol


def loop(t):
    """Anorthite fractions of liquid and solid in equilibrium at t (K)."""
    ka = np.exp(-HA / R * (1 / t - 1 / TA))
    kb = np.exp(-HB / R * (1 / t - 1 / TB))
    xs = (1 - kb) / (ka - kb)
    return ka * xs, xs


fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.6), gridspec_kw=dict(width_ratios=[1, 1.05], wspace=0.28))
a.set_xlim(-0.35, 4.3)
a.set_ylim(-0.4, 7.7)
a.axis("off")


def box(x, y, s, c):
    a.text(x, y, s, ha="center", va="center", fontsize=9.5, color=INK,
           bbox=dict(boxstyle="square,pad=0.25", fc="white", ec=c, lw=1.4))


left = ["olivine", "pyroxene", "amphibole", "biotite"]
ys = [6.3, 5.3, 4.3, 3.3]
for s, y in zip(left, ys):
    box(1.0, y, s, RED)
for y in ys[:-1]:
    arrow(a, (1.0, y - 0.28), (0, -0.44), RED, 1.5)
box(3.2, 6.3, "Ca plagioclase", BLUE)
box(3.2, 3.3, "Na plagioclase", BLUE)
arrow(a, (3.2, 5.95), (0, -2.3), BLUE, 3)
for s, y in zip(["K-feldspar", "muscovite", "quartz"], [1.9, 1.0, 0.1]):
    box(2.1, y, s, INK)
arrow(a, (1.15, 3.0), (0.6, -0.8), RED, 1.5)
arrow(a, (3.0, 2.8), (-0.5, -0.6), BLUE, 1.5)
a.text(1.0, 7.0, "discontinuous", ha="center", fontsize=10)
a.text(3.2, 7.0, "continuous", ha="center", fontsize=10)
arrow(a, (0.0, 6.5), (0, -6.5), INK, 1.2)
a.text(-0.05, 6.65, "1200 °C", ha="center", fontsize=9)
a.text(-0.05, -0.32, "600 °C", ha="center", fontsize=9)

t = np.linspace(TB + 0.1, TA - 0.1, 24)
l, s = loop(t)
l, s = 100 * l, 100 * s
b.plot(l, t - 273.15, color=RED)
b.plot(s, t - 273.15, color=BLUE, ls="--")
b.plot([50, 50], [1220, 1560], color=INK, lw=0.9, ls=":")
b.plot([50, 82.6], [1454, 1454], color=INK, lw=1)
b.plot([32.8, 73.1], [1400, 1400], color=INK, lw=1)
b.plot([11.0, 50], [1283.4, 1283.4], color=INK, lw=1)
b.plot([50, 32.8, 11.0], [1454, 1400, 1283.4], "o", color=RED, ms=5)
b.plot([82.6, 73.1, 50], [1454, 1400, 1283.4], "s", color=BLUE, ms=5)
b.text(8, 1470, "liquid", fontsize=11)
b.text(78, 1220, "solid", fontsize=11)
b.text(84, 1445, "first", fontsize=9, va="center")
b.text(52, 1262, "last", fontsize=9)
b.set_xlim(0, 100)
b.set_ylim(1100, 1570)
b.set_xlabel("anorthite (%)")
b.set_xticks([0, 50, 100])
b.set_ylabel("T (°C)")
b.set_yticks([1100, 1300, 1500])
b.text(26, 1405, "liquidus", fontsize=9, ha="right")
b.text(30, 1155, "solidus", fontsize=9)
save(fig)
