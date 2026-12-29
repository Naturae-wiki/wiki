import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

nu = np.linspace(520, 814, 197)
fig, ax = plt.subplots(figsize=(7, 3.6), layout="constrained")
for m, c, ls in ((1, BLUE, "-"), (2, OCHRE, "--"), (4, RED, "-.")):
    ax.plot(nu, 1 - np.exp(-m * 1e4 * np.exp(-np.abs(nu - 667) / 10)), color=c, ls=ls, label=f"{m} × gas")
ax.set(xlabel=r"wavenumber (cm$^{-1}$)", ylabel="absorbed fraction", ylim=(0, 1.08), xlim=(520, 814))
ax.legend(loc="lower center")
save(fig)
