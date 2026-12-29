"""Plagioclase melting loop (ideal model) and a symmetric regular-solution solvus."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

R = 8.314
TA, HA = 1553 + 273.15, 133e3   # anorthite
TB, HB = 1118 + 273.15, 62.8e3  # albite


def loop(t):
    T = t + 273.15
    a = np.exp(-HA / R * (1 / T - 1 / TA))
    b = np.exp(-HB / R * (1 / T - 1 / TB))
    xs = (1 - b) / (a - b)
    return 100 * a * xs, 100 * xs


fig, (ax, bx) = plt.subplots(1, 2, figsize=(9, 4.1), gridspec_kw=dict(width_ratios=[1.35, 1]))
t = np.linspace(1118, 1553, 25)
xl, xs = loop(t)
ax.plot(xl, t, color=RED)
ax.plot(xs, t, color=BLUE, ls="--")
ax.plot([50, 50], [1080, 1580], color=INK, lw=1, ls=":")
l, s = loop(1400)
ax.plot([l, s], [1400, 1400], color=INK, lw=1.3, marker="o", ms=5)
ax.text(l - 2, 1407, "L", ha="right")
ax.text(s + 2, 1385, "S")
ax.text(12, 1490, "melt")
ax.text(68, 1180, "crystals")
ax.text(34, 1300, "melt +\ncrystals", ha="center")
ax.text(17, 1395, "liquidus", color=RED, ha="center")
ax.text(66, 1310, "solidus", color=BLUE)
ax.set(xlim=(0, 100), ylim=(1080, 1580), xlabel="anorthite (mol %)", ylabel="temperature (°C)",
       xticks=[0, 50, 100], yticks=[1100, 1300, 1500], title="Plagioclase loop")

Tc = 923.15
x = np.concatenate([np.linspace(0.004, 0.45, 25), np.linspace(0.47, 0.499, 4)])
T = 2 * Tc * (1 - 2 * x) / np.log((1 - x) / x)
X = np.concatenate([x, [0.5], 1 - x[::-1]]) * 100
Y = np.concatenate([T, [Tc], T[::-1]]) - 273.15
bx.plot(X, Y, color=INK)
g = np.interp(400, T - 273.15, x) * 100
bx.plot([g, 100 - g], [400, 400], color=INK, lw=1.3, marker="o", ms=5)
arrow(bx, (50, 780), (0, -100), lw=1.5)
bx.text(50, 795, "one feldspar", ha="center")
bx.text(50, 480, "two feldspars", ha="center")
bx.set(xlim=(0, 100), ylim=(200, 850), xlabel="K-feldspar (mol %)", xticks=[0, 50, 100],
       yticks=[200, 400, 600, 800], title="Solvus")
fig.tight_layout()
save(fig)
