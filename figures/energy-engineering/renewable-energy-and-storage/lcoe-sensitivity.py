"""Levelised cost against discount rate and capacity factor. Used by content/energy-engineering/renewable-energy-and-storage/levelised-cost-of-energy.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save  # noqa: E402

crf = lambda r, n=25: r / (1 - (1 + r) ** -n)  # noqa: E731
lcoe = lambda I, F, cf, r, v=0: (I * crf(r) + F) / (8.76 * cf) + v  # noqa: E731
v = 30 / 0.55
fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 6.4))
r = np.linspace(0.005, 0.14, 8)
a.plot(r * 100, lcoe(800, 15, 0.16, r), color=BLUE)
a.plot(r * 100, lcoe(900, 25, 0.55, r, v), "--", color=RED)
a.text(4.2, 40, "solar plant", color=BLUE, fontsize=10)
a.text(1.0, 83, "gas plant, capacity factor 0.55", color=RED, fontsize=10)
a.set(xlim=(0, 14), ylim=(0, 100), xlabel="real discount rate (% per year)", ylabel="LCOE (EUR/MWh)")
c = np.concatenate([np.linspace(0.06, 0.2, 9), np.linspace(0.25, 0.9, 7)])
b.plot(c, lcoe(900, 25, c, 0.07, v), "--", color=RED)
b.axhline(v, color=INK, lw=0.9, ls=":")
b.text(0.89, 28, "fuel alone, 55", fontsize=10, ha="right")
for x in (0.1, 0.55):
    y = lcoe(900, 25, x, 0.07, v)
    b.plot([x], [y], "o", color=INK, ms=6)
    b.text(x + 0.02, y + 6, f"{y:.0f}", fontsize=10)
b.text(0.24, 122, "gas plant at 7%", color=RED, fontsize=10)
b.set(xlim=(0, 0.9), ylim=(0, 260), xlabel="capacity factor", ylabel="LCOE (EUR/MWh)")
b.set_xticks([0, 0.2, 0.4, 0.6, 0.8])
b.set_yticks([0, 100, 200])
a.set_yticks([0, 50, 100])
a.set_xticks([0, 5, 10])
save(fig)
