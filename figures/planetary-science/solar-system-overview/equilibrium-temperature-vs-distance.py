"""Equilibrium temperature of a fast-rotating planet against distance from the Sun, for Bond
albedos 0, 0.3 and 0.8, computed from the solar constant 1368 W/m2 and the Stefan-Boltzmann law,
with the semi-major axes of Venus, Earth, Ceres, Jupiter and Neptune marked, and Triton's measured
surface temperature range of 35 to 40 K shown as a bar.
Used by content/planetary-science/solar-system-overview/planetary-equilibrium-temperature.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

S, sigma = 1368.0, 5.670e-8
a = np.logspace(np.log10(0.3), np.log10(50), 40)
fig, ax = plt.subplots(figsize=(6.4, 4.0))
for A, c, ls, ya in [(0.0, RED, "-", 0.45), (0.3, OCHRE, "--", 0.45), (0.8, BLUE, ":", 0.45)]:
    T = (S * (1 - A) / (4 * sigma * a**2)) ** 0.25
    ax.plot(a, T, color=c, ls=ls, lw=2, label=f"Bond albedo {A:g}")
for name, d in [("Venus", 0.72), ("Earth", 1.0), ("Ceres", 2.77), ("Jupiter", 5.2), ("Neptune", 30.06)]:
    ax.axvline(d, color="#bbb", lw=0.8, zorder=0)
    ax.text(d * 1.04, 1150, name, rotation=90, va="top", fontsize=10, color=INK)
ax.plot([30.06, 30.06], [35, 40], color=INK, lw=5, solid_capstyle="butt")
ax.text(18, 28, "Triton, measured 35 to 40 K", fontsize=10, ha="right", color=INK)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xticks([0.3, 1, 3, 10, 30]); ax.set_xticklabels(["0.3", "1", "3", "10", "30"])
ax.set_yticks([30, 100, 300, 1000]); ax.set_yticklabels(["30", "100", "300", "1000"])
ax.minorticks_off()
ax.set_ylim(20, 1200)
ax.legend(loc="lower left", fontsize=10, frameon=False)
ax.set_xlabel("distance from the Sun (au)"); ax.set_ylabel("equilibrium temperature (K)")
fig.tight_layout()
save(fig)
