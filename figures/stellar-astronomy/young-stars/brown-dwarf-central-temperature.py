"""Central temperature of a contracting ball of hydrogen as it shrinks, in the crude model
kT = G M m_p / R - hbar^2 n_e^(2/3) / m_e with n_e = M / (m_p R^3). Each mass has a maximum
temperature, reached when electron degeneracy halts the contraction. Used by
content/stellar-astronomy/young-stars/brown-dwarfs.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

G, mp, me, hb, k = 6.674e-11, 1.673e-27, 9.109e-31, 1.0546e-34, 1.381e-23
MJ, RJ = 1.898e27, 7.149e7
R = np.linspace(0.25, 4, 80) * RJ
fig, ax = plt.subplots(figsize=(6.4, 4))
for m, c, ls in ((10, BLUE, ":"), (20, GREEN, "--"), (40, RED, "-")):
    M = m * MJ
    T = (G * M * mp / R - hb**2 * (M / mp) ** (2 / 3) / (me * R**2)) / k
    ax.plot(R / RJ, T / 1e6, color=c, ls=ls, lw=2, label=f"{m} Jupiter masses")
ax.axhline(3, color=INK, lw=1, ls="-.")
ax.text(3.9, 3.45, "3 million K", ha="left", fontsize=12)
ax.legend(loc="upper left", fontsize=12, frameon=False)
ax.set_xlim(4, 0.25)
ax.set_ylim(0, 12)
ax.set_xticks([4, 3, 2, 1])
ax.set_yticks([0, 4, 8, 12])
ax.set_xlabel("radius in Jupiter radii (shrinking to the right)")
ax.set_ylabel("central temperature (million K)")
save(fig)
