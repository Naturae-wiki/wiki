"""Terminal voltage of a parallel group, and heat balance of a cell. Used by content/energy-engineering/renewable-energy-and-storage/battery-packs.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save  # noqa: E402

fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 6.8))
# schematic open-circuit voltage against charge removed, as a smooth illustrative function
ocv = lambda q, Q: 3.0 + 0.5 * (1 - np.exp(-(1 - q / Q) / 0.03)) + 0.7 * (1 - q / Q)  # noqa: E731
for Q, st, name, c in ((50, "-", "50 Ah cells", BLUE), (45, "--", "45 Ah cell", RED)):
    q = np.concatenate([np.linspace(0, 0.85 * Q, 3), np.linspace(0.88 * Q, Q, 9)])
    a.plot(q, ocv(q, Q), st, color=c)
a.axhline(3.0, color=INK, lw=0.8, ls=":")
a.axvline(45, color=INK, lw=0.8, ls=":")
a.text(1, 3.04, "lower limit", fontsize=10)
a.text(44.4, 4.05, "discharge\nmust stop", fontsize=10, ha="right")
a.text(46.2, 3.62, "50 Ah cells", color=BLUE, fontsize=10)
a.text(39, 3.32, "45 Ah cell", color=RED, fontsize=10, ha="right")
a.set(xlim=(0, 55), ylim=(2.9, 4.3), xlabel="charge delivered (Ah)", ylabel="cell voltage (V)")

R, Ea = 8.314, 1.2e5
T0 = 298.15
Tc = Ea / 2 / R * (1 - np.sqrt(1 - 4 * R * T0 / Ea))
T = np.linspace(298.15, 318.15, 15)
gen = lambda T, k: k * np.exp(-Ea / R * (1 / T - 1 / Tc))  # noqa: E731
slope = Ea / (R * Tc**2)            # tangent loss line when k = 1
for k, st, y in ((0.5, "-", 0), (1, "-", 0), (1.6, "-", 0)):
    g = gen(T, k)
    m = g < 3.3
    b.plot(T[m] - T0, g[m], st, color=RED)
b.plot(T - T0, slope * (T - T0), "--", color=BLUE)
b.plot([Tc - T0], [1], "o", color=INK, ms=6)
b.text(14.6, 3.12, "heat removed", color=BLUE, fontsize=10)
b.text(3.6, 2.3, "too much heat:\nrunaway", color=RED, fontsize=10, ha="center")
b.text(14.2, 0.95, "stable", color=RED, fontsize=10)
b.text(Tc - T0 + 0.3, 0.72, f"{Tc - T0:.1f} K", fontsize=10)
b.set_xticks(range(0, 21, 5))
b.set(xlim=(0, 20), ylim=(0, 3.4), xlabel="cell temperature above coolant (K)", ylabel="heat rate (relative)")
a.set_yticks([3, 3.5, 4])
b.set_yticks([0, 1, 2, 3])
save(fig)
