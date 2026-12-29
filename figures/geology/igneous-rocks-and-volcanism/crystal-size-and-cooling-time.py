import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.7))
u = np.linspace(0, 1, 51)
gr = u * np.exp(-u / 0.22)
nu = np.exp(-((u - 0.62) / 0.13) ** 2)
a.plot(u, gr / gr.max(), color=BLUE)
a.plot(u, nu, color=RED, ls="--")
a.text(0.30, 1.03, "growth", color=BLUE, ha="center")
a.text(0.70, 1.03, "nucleation", color=RED, ha="center")
for x, s in [(0.17, "few, large"), (0.62, "many, small"), (0.95, "glass")]:
    a.text(x, 0.06, s, fontsize=9, ha="center")
a.set(xlim=(0, 1.05), ylim=(0, 1.18), xticks=[], yticks=[], xlabel="supercooling",
      ylabel="relative rate")

L = np.array([0.1, 1e4])
yr = 3.156e7
b.loglog(L, (L / 2) ** 2 / 1e-6 / yr, color=INK)
for d, s, off, ha in [(1, "dike 1 m\n3 days", (8, -20), "left"), (100, "sill 100 m\n80 years", (8, -20), "left"),
                      (2000, "pluton 2 km\n30,000 years", (-8, 2), "right")]:
    b.plot(d, (d / 2) ** 2 / 1e-6 / yr, "o", color=RED)
    b.annotate(s, (d, (d / 2) ** 2 / 1e-6 / yr), xytext=off, textcoords="offset points", fontsize=9, ha=ha)
b.set(xticks=[0.1, 10, 1000], yticks=[1e-3, 1, 1e3, 1e6], xlabel="thickness of the body (m)", ylabel="cooling time (years)")
b.set_xticklabels(["0.1", "10", "1000"])
b.minorticks_off()
fig.tight_layout()
save(fig)
