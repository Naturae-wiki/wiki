"""The initial mass function in three common forms, Salpeter (single power law, slope 2.35),
Kroupa (broken power law, slopes 1.3 and 2.3 with a break at 0.5 M_sun) and Chabrier
(log-normal for systems below 1 M_sun, peak 0.22 M_sun, width 0.575 dex, power law above), each normalised to the same number of stars per unit
log mass at 1 M_sun. Plotted as dN/dlog m against m.
Used by content/stellar-astronomy/clusters-and-populations/initial-mass-function.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"   # real text keeps the file small
m = np.logspace(np.log10(0.08), np.log10(100), 40)
sal = m ** -1.35                                   # dN/dlog m = m * xi(m)
kro = np.where(m < 0.5, (m / 0.5) ** -0.3 * 0.5 ** -1.3, m ** -1.3)
mc, s = 0.22, 0.575                                # Chabrier system mass function
chab_lo = np.exp(-(np.log10(m) - np.log10(mc)) ** 2 / (2 * s ** 2))
chab_lo /= np.exp(-(0 - np.log10(mc)) ** 2 / (2 * s ** 2))
chab = np.where(m < 1, chab_lo, m ** -1.3)

fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.loglog(m, sal, color=INK, lw=2, ls="--", label="Salpeter")
ax.loglog(m, kro, color=BLUE, lw=2.5, label="Kroupa")
ax.loglog(m, chab, color=RED, lw=2, ls=":", label="Chabrier")
ax.axvline(8, color=OCHRE, lw=1)
ax.text(8.8, 3, "8 M_sun", color=OCHRE)
ax.set_xlabel("stellar mass at birth m (M_sun)")
ax.set_ylabel("dN / d log m (relative)")
ax.set_xticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])
ax.set_yticks([1e-2, 1, 1e2], ["0.01", "1", "100"])
ax.legend(frameon=False)
fig.tight_layout()
save(fig)
