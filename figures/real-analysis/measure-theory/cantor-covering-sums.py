import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.4, 3.8))
n = np.arange(0, 11)
for s, c, lab in ((0.5, RED, "$s=0.5$"), (np.log(2) / np.log(3), INK, r"$s=\ln 2/\ln 3$"), (0.8, BLUE, "$s=0.8$")):
    y = 2.0**n * 3.0 ** (-n * s)
    ax.semilogy(n, y, "o-", color=c, ms=4)
    ax.text(10.25, y[-1], lab, color=c, va="center")
ax.set_xlim(0, 13)
ax.set_xticks([0, 2, 4, 6, 8, 10])
ax.set_yticks([0.1, 1, 10], ["0.1", "1", "10"])
ax.set_xlabel("stage $n$")
ax.set_ylabel("$2^n\\,3^{-ns}$")
fig.tight_layout()
save(fig)
