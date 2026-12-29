"""Hydrogen density against pressure, and energy chain of the round trip. Used by content/energy-engineering/renewable-energy-and-storage/hydrogen-energy.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save  # noqa: E402

Rs, b0, T = 8.314462 / 2.016e-3, 7.69e-3, 288.15
fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 6.4))
p = np.linspace(0, 1000, 11)
a.plot(p, p * 1e5 / (Rs * T), "--", color=BLUE)
a.plot(p, p * 1e5 / (Rs * T + b0 * p * 1e5), color=RED)
a.axhline(70.8, color=INK, lw=0.9, ls=":")
for q in (350, 700):
    r = q * 1e5 / (Rs * T + b0 * q * 1e5)
    a.plot([q], [r], "o", color=INK, ms=6)
    a.text(q + 12, r - 6.5, f"{q} bar: {r:.0f}", fontsize=10)
a.text(20, 73, "liquid, 1 bar", fontsize=10)
a.text(490, 47, "ideal gas", color=BLUE, fontsize=10, ha="right")
a.text(860, 53, "real gas", color=RED, fontsize=10, ha="center")
a.set(xlim=(0, 1000), ylim=(0, 85), xlabel="pressure at 15 °C (bar)", ylabel="density (kg/m³)")

F = 96485.33 / 2.016e-3 / 3.6e6
el = 2 * F * 1.8
aux = el / 0.93
comp = (Rs * T * np.log(35) + b0 * 680e5) / 3.6e6 / 0.6
fc = 2 * F * 0.65
steps = [("electricity in", aux + comp, "#777777"), ("hydrogen", 2 * F * 1.481, BLUE),
         ("fuel cell", fc, BLUE), ("electricity out", fc * 0.92, RED)]
for i, (n, v, c) in enumerate(steps):
    b.bar(i, v, color=c, width=0.55)
    b.text(i, v + 1.2, f"{v:.1f}", ha="center", fontsize=10)
b.set_xticks(range(4), [s[0] for s in steps], fontsize=10)
b.set(ylim=(0, 64), ylabel="energy (kWh per kg)")
b.grid(False)
a.set_xticks([0, 500, 1000])
a.set_yticks([0, 40, 80])
b.set_yticks([0, 20, 40, 60])
save(fig)
