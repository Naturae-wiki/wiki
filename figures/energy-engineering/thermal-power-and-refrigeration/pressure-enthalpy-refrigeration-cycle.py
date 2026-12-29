"""Refrigeration cycle of the page on a pressure-enthalpy diagram of R134a, to scale. Needs CoolProp (pip install CoolProp)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save
from CoolProp.CoolProp import PropsSI

F, K = "R134a", 273.15
def H(k1, v1, k2, v2):
    return PropsSI("H", k1, v1, k2, v2, F) / 1e3

fig, ax = plt.subplots(figsize=(7, 5.4))
tc = PropsSI("Tcrit", F)
T = np.r_[np.linspace(233, 363, 27), np.linspace(366, tc - 0.15, 9)]
P = [PropsSI("P", "T", t, "Q", 0, F) / 1e6 for t in T]
pc = PropsSI("pcrit", F) / 1e6
hc = (H("T", T[-1], "Q", 0) + H("T", T[-1], "Q", 1)) / 2
ax.semilogy([H("T", t, "Q", 0) for t in T] + [hc] + [H("T", t, "Q", 1) for t in T[::-1]],
            P + [pc] + P[::-1], color=INK, lw=1.4)
ax.plot(hc, pc, "o", color=INK, ms=4)
ax.text(hc, pc * 1.1, "critical point", ha="center", va="bottom", fontsize=10)

lo, hi = (PropsSI("P", "T", t + K, "Q", 1, F) for t in (-10, 40))
h1, h3 = H("P", lo, "Q", 1), H("P", hi, "Q", 0)
s1 = PropsSI("S", "P", lo, "Q", 1, F)
p = np.geomspace(lo, hi, 9)
hs = np.array([H("S", s1, "P", q) for q in p])
h2 = h1 + (hs[-1] - h1) / 0.7
print(h1, hs[-1], h2, h3, lo, hi)
ax.plot(hs, p / 1e6, color=BLUE, lw=1.6, ls="--")
a, b = lo / 1e6, hi / 1e6
ax.plot([h1, h2, h3, h3, h1], [a, b, b, a, a], color=BLUE, lw=2.4)
ax.plot([h1, h2, h3, h3], [a, b, b, a], "o", color=BLUE, ms=5)
for x, y, dx in ((330, b, -14), (330, a, 14)):
    arrow(ax, (x, y), (dx, 0), color=BLUE)
for x, y, t, ha, va in ((h1 + 4, a, "1", "left", "top"), (h2 + 4, b, "2", "left", "bottom"), (h3 - 4, b, "3", "right", "bottom"),
                        (h3 - 4, a, "4", "right", "top"), (hs[-1] - 2, b * 1.05, "2s", "left", "bottom")):
    ax.text(x, y, t, color=BLUE, ha=ha, va=va, fontsize=13)
ax.text(325, b * 1.08, "condenser, 40 °C", color=RED, ha="center", va="bottom", fontsize=11)
ax.text(325, a / 1.1, "evaporator, −10 °C", color=RED, ha="center", va="top", fontsize=11)
ax.text(h3 + 5, 0.45, "valve", color=RED, ha="left", va="center", fontsize=11)
ax.text(429, 0.45, "compressor", color=RED, ha="left", va="center", fontsize=11)
ax.text(170, 1.6, "liquid", ha="center", fontsize=11)
ax.text(455, 0.1, "vapour", ha="center", fontsize=11)
ax.text(300, 0.085, "liquid + vapour", ha="center", fontsize=11)
ax.set(xlim=(140, 490), ylim=(0.05, 6), xlabel="specific enthalpy $h$ (kJ/kg)", ylabel="pressure (MPa)")
ax.set_xticks([200, 300, 400]); ax.set_yticks([0.1, 1], ["0.1", "1"])
ax.minorticks_off()
save(fig)
