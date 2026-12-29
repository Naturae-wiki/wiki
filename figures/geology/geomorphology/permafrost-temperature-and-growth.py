"""Left: yearly range of ground temperature (conduction only). Right: permafrost depth at Prudhoe Bay (table quoted by Wikipedia) and a square-root law."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.4), layout="constrained")
Tm, A = -8.0, 15.0
d = np.sqrt(1.2e-6 * 365.25 * 86400 / np.pi)
z = np.linspace(0, 15, 40)
warm, cold = Tm + A * np.exp(-z / d), Tm - A * np.exp(-z / d)
za = d * np.log(A / -Tm)
a.axhspan(0, za, color=RED, alpha=.10, lw=0)
a.axhspan(za, 15, color=BLUE, alpha=.08, lw=0)
a.plot(warm, z, color=RED, lw=2)
a.plot(cold, z, color=BLUE, lw=2, ls="--")
a.axvline(0, color=INK, lw=1)
a.plot(0, za, "o", color=INK)
a.set(xlim=(-25, 10), ylim=(15, 0), xticks=[-20, -10, 0, 10], yticks=[0, 5, 10, 15],
      xlabel="temperature (°C)", ylabel="depth (m)")
a.text(9.7, 1.9, "active\nlayer", ha="right", fontsize=11)
a.text(9.7, 9, "permafrost", ha="right", fontsize=11)
a.text(0.7, 6.4, "warmest", color=RED, fontsize=11, ha="left")
a.text(-11.6, 6.4, "coldest", color=BLUE, fontsize=11, ha="right")

t = np.array([1, 350, 3500, 35000, 1e5, 2.25e5, 7.75e5])
D = np.array([4.44, 79.9, 219.3, 461.4, 567.8, 626.5, 687.7])
b.loglog(t, D, "o-", color=INK, lw=1.2)
s = np.array([1, 1e6])
b.loglog(s, 4.44 * np.sqrt(s), color=RED, ls="--", lw=1.8)
b.set(xlim=(.7, 1.5e6), ylim=(3, 3000), xlabel="time (years)", ylabel="permafrost depth (m)")
b.set_xticks([1, 100, 1e4, 1e6])
b.minorticks_off()
b.text(300, 170, "square-root law", color=RED, fontsize=11, ha="right")
b.text(2e4, 190, "Prudhoe Bay", fontsize=11)
save(fig)
