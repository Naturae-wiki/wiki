"""Ratio of two-body relaxation time to crossing time, N/(8 ln N), against the number of stars N,
with typical open clusters, globular clusters and a large galaxy marked.
Used by content/stellar-astronomy/clusters-and-populations/globular-clusters.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

N = np.logspace(2, 12, 30)
fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.loglog(N, N / (8 * np.log(N)), color=INK, lw=2)
for n, name, c, m in [(1e3, "open cluster", GREEN, "s"), (1e6, "globular cluster", RED, "o"),
                      (1e11, "large galaxy", BLUE, "^")]:
    r = n / (8 * np.log(n))
    ax.plot(n, r, m, color=c, ms=9)
    ax.annotate(name, (n, r), xytext=(12, -16), textcoords="offset points", fontsize=12)
ax.set_xlabel("number of stars N")
ax.set_ylabel("relaxation time / crossing time")
ax.set_xticks([1e2, 1e4, 1e6, 1e8, 1e10, 1e12])
ax.set_yticks([1e1, 1e3, 1e5, 1e7, 1e9])
ax.minorticks_off()
save(fig)
