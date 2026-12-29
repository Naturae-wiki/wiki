"""Pre-main-sequence track of a one-solar-mass star on the HR diagram. The Hayashi segment is
computed from the contraction law of a fully convective n = 1.5 polytrope radiating at a fixed
effective temperature of 4000 K (an illustrative value), with dots at the computed ages; the
Henyey segment to the zero-age main sequence is drawn schematically. Used by the page
stellar-astronomy/young-stars/pre-main-sequence-evolution."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

G, sig, M, Rs, Ls, yr = 6.674e-11, 5.670e-8, 1.989e30, 6.957e8, 3.828e26, 3.156e7
T = 4000.0
R = lambda t: (G * M**2 / (28 * np.pi * sig * T**4 * t * yr)) ** (1 / 3)
L = lambda t: 4 * np.pi * R(t) ** 2 * sig * T**4 / Ls

fig, ax = plt.subplots(figsize=(6.4, 4.4))
t = np.logspace(3.5, np.log10(2.5e6), 20)
ax.plot([T] * len(t), L(t), color=BLUE, lw=2.5, label="Hayashi track (computed)")
tt = np.linspace(0, 1, 15)
hx, hy = T + (5772 - T) * tt, L(2.5e6) * (1 - 0.15 * np.sin(np.pi * tt)) + (0.7 - L(2.5e6)) * tt
ax.plot(hx, hy, color=RED, lw=2.5, ls="--", label="Henyey track (schematic)")
for age, lab in [(1e4, "10 kyr"), (1e5, "100 kyr"), (1e6, "1 Myr")]:
    ax.plot(T, L(age), "o", color=INK, ms=6)
    ax.text(T - 90, L(age), lab, va="center", fontsize=12)
ax.plot(5772, 0.7, "*", color=INK, ms=14)
ax.text(5772, 0.48, "ZAMS", ha="center", fontsize=12)
ax.set_xlim(6500, 3200)
ax.set_yscale("log")
ax.set_ylim(0.3, 80)
ax.set_xticks([6000, 5000, 4000])
ax.set_xlabel("effective temperature (K)")
ax.set_ylabel("luminosity (solar units)")
ax.legend(loc="upper left", fontsize=11, frameon=False)
save(fig)
