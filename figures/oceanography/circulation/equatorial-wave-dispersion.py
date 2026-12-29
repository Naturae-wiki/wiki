"""Dispersion curves of equatorial shallow-water waves and Kelvin-wave profile (equatorial-currents-and-waves)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.9), gridspec_kw={"width_ratios": [1.6, 1]})
k = np.linspace(-4, 4, 81)
for n in (1, 2):
    r = np.array([np.sort(np.roots([1, 0, -(q * q + 2 * n + 1), -q]).real) for q in k])
    a.plot(k, r[:, 2], color=INK, lw=1.4)
    m = k < 0
    a.plot(k[m], r[m, 1], color=BLUE, lw=1.8)
a.plot(k, k / 2 + np.sqrt(k * k / 4 + 1), color=OCHRE, lw=1.8)
a.plot([0, 4], [0, 4], color=RED, lw=2.4)
a.axvline(0, color=INK, lw=0.7)
a.set(xlim=(-4, 4), ylim=(0, 4), xlabel="wavenumber", ylabel="frequency")
a.text(-0.12, 3.4, "gravity,\n$n=1,2$", ha="right", va="center")
a.text(2.2, 1.6, "Kelvin", color=RED)
a.text(-3.8, 0.75, "mixed, $n=0$", color=OCHRE)
a.annotate("Rossby, $n=1,2$", xy=(-0.55, 0.2), xytext=(1.1, 0.3), color=BLUE, va="center",
           arrowprops=dict(arrowstyle="->", color=BLUE, lw=1))
y = np.linspace(-1000, 1000, 101)
b.plot(np.exp(-(y / 318) ** 2 / 2), y, color=RED, lw=2.4)
b.axhline(0, color=INK, lw=0.7)
b.set(xlim=(0, 1.1), xlabel="$h/h_0$", ylabel="distance north of equator, km")
fig.tight_layout()
save(fig)
