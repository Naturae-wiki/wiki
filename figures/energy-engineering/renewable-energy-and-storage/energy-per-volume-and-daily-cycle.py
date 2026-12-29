"""Ideal energy per volume of several stores, and stored energy over a day. Used by content/energy-engineering/renewable-energy-and-storage/energy-storage.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save  # noqa: E402

T0 = 288.15
water, salt = 1000 * 4186, 1500 * 1800
exergy = lambda C, a, b: C * ((a - b) - T0 * np.log(a / b)) / 3.6e6  # noqa: E731
r = 70
rows = [("water raised 300 m", 1000 * 9.81 * 300 / 3.6e6),
        ("air at 70 bar", 1e5 * r * (np.log(r) - 1 + 1 / r) / 3.6e6),
        ("water at 90 °C", exergy(water, 363.15, 288.15)),
        ("steel rim", 600e6 / 2 / 3.6e6),
        ("salt, 565 to 290 °C", exergy(salt, 838.15, 563.15)),
        ("Li-ion cells", 300)]
fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 6.2), height_ratios=[1.25, 1])
for i, (n, v) in enumerate(rows):
    a.barh(-i, v, color=BLUE, height=0.55)
    a.text(v * 1.15, -i, f"{v:.2g}" if v < 100 else f"{v:.0f}", va="center", fontsize=10)
a.set_yticks([-i for i in range(6)], [n for n, _ in rows], fontsize=10)
a.set(xscale="log", xlim=(0.3, 1000), xlabel="work available per volume (kWh/m³)")
a.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
a.minorticks_off()
a.grid(False)

Epot = 1000 * 9.81 * 300 * 5e5 / 3.6e9
up, down = Epot / (100 * 0.88), Epot * 0.90 / 90
t = [0, 1, 1 + up, 17, 17 + down, 24]
b.plot(t, [0, 0, Epot, Epot, 0, 0], color=INK)
b.text(1 + up / 2 + 0.6, 150, "pump 100 MW", color=BLUE, fontsize=10)
b.text(18.3, 350, "turbine 90 MW", color=RED, fontsize=10)
b.text(11.3, 350, "409 MWh", ha="center", fontsize=10)
b.set(xlim=(0, 24), ylim=(0, 450), xlabel="time (h)", ylabel="stored (MWh)")
b.set_xticks(range(0, 25, 6))
b.set_yticks([0, 200, 400])
save(fig)
