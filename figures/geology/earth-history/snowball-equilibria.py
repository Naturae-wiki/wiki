"""Three equilibria of a one-box climate with ice-dependent albedo, and the greenhouse needed to thaw.

Model and constants are stated in content/geology/earth-history/snowball-earth.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

SIG, S, C0 = 5.670e-8, 0.94 * 1366, 273.15
E0 = 1366 / 4 * 0.70 / (SIG * 288**4)
absorbed = lambda T: S / 4 * (1 - np.interp(T, [C0 - 10, C0 + 5], [0.60, 0.30]))
emitted = lambda T, e: e * SIG * T**4
E1 = absorbed(C0 - 10) / (SIG * (C0 - 10)**4)
fig, ax = plt.subplots(figsize=(7.4, 4.5))
T = np.linspace(228, 312, 40)
kink = np.array([228, C0 - 10, C0 + 5, 312])
ax.plot(kink - C0, absorbed(kink), color=RED, lw=2.4)
ax.plot(T - C0, emitted(T, E0), color=BLUE, lw=2)
ax.plot(T - C0, emitted(T, E1), color=BLUE, lw=2, ls="--")
g = np.linspace(230, 310, 80001)
d = absorbed(g) - emitted(g, E0)
roots = g[:-1][d[:-1] * d[1:] < 0]
hot = (S / 4 * .7 / (SIG * E1))**.25
print(E0, E1, roots - C0, hot - C0)
for r, n, st in zip(roots, ["snowball", "unstable", "mild"], [1, 0, 1]):
    ax.plot(r - C0, absorbed(r), "o", ms=9, mfc=INK if st else "white", mec=INK, mew=1.5, zorder=5)
ax.text(roots[0] - C0 - 1, 133, "snowball", ha="right")
ax.text(roots[1] - C0 - 2, absorbed(roots[1]) + 3, "unstable", ha="right")
ax.text(roots[2] - C0 - .5, 236, "mild", ha="center")
ax.plot(-10, absorbed(C0 - 10), "s", ms=8, color=INK, zorder=5)
ax.plot(hot - C0, absorbed(hot), "D", ms=8, color=INK, zorder=5)
ax.text(-9, 119, "thaw begins", ha="left")
ax.text(hot - C0 + .5, 209, "hot\naftermath", ha="left", va="center")
ax.text(-44, 147, "sunlight absorbed", color=RED)
ax.text(17, 262, "emitted,\nordinary greenhouse", color=BLUE, ha="right", va="center")
ax.text(43, 178, "emitted,\nstrong greenhouse\n(dashed)", color=BLUE, ha="right", va="top")
ax.set(xlim=(-45, 44), ylim=(70, 285), xlabel="mean surface temperature (°C)", ylabel="flux (W/m²)")
ax.set_xticks([-40, -20, 0, 20, 40])
ax.set_yticks([100, 150, 200, 250])
ax.grid(False)
save(fig)
