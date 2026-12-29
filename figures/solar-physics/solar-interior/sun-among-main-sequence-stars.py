"""Main-sequence lifetime against mass for the seven spectral types tabulated in OpenStax
Astronomy 2e (O5 to M0), with the scaling t proportional to M^-3 that follows from L ~ M^4,
normalised to 10 billion years at one solar mass. The Sun is marked with its present age.
Used by solar-physics/solar-interior/the-sun-as-a-star."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

types = ["O5", "B0", "A0", "F0", "G0", "K0", "M0"]
mass = np.array([40, 16, 3.3, 1.7, 1.1, 0.8, 0.4])
life = np.array([1e6, 1e7, 5e8, 2.7e9, 9e9, 1.4e10, 2e11])

fig, ax = plt.subplots(figsize=(6.4, 4.2))
m = np.array([0.3, 50.0])
ax.plot(m, 1e10 * m ** -3.0, color=BLUE, lw=1.5, ls="--", label="scaling M^-3")
ax.plot(mass, life, "o", color=INK, ms=6, label="tabulated")
for t, x, y in zip(types, mass, life):
    ax.annotate(t, (x, y), xytext=(7, 4), textcoords="offset points", fontsize=12)
ax.plot([1], [4.5e9], "s", color=RED, ms=8, label="Sun today")
ax.annotate("Sun at end", (1, 1e10), xytext=(1.25, 6e10), fontsize=12,
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("mass (solar masses)"); ax.set_ylabel("lifetime (years)")
ax.set_xticks([0.5, 1, 5, 40]); ax.set_xticklabels(["0.5", "1", "5", "40"])
ax.set_yticks([1e6, 1e8, 1e10, 1e12])
ax.minorticks_off()
ax.legend(fontsize=11, loc="upper right", frameon=False)
fig.tight_layout()
save(fig)
