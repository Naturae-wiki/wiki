import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7, 4.2))
n = np.unique(np.round(np.geomspace(1, 300, 28)))
for p, color, name in [(0.5, GREEN, r"$1/\sqrt{n}$"), (1, RED, "$1/n$"), (2, BLUE, "$1/n^2$")]:
    ax.plot(n, n ** -p, "o-", color=color, ms=3, lw=1)
    ax.text(340, 300.0 ** -p, name, color=color, va="center", fontsize=12)
ax.axhline(0.1, color=INK, lw=1, ls="--")
ax.text(1.1, 0.075, "$0.1$", va="top", fontsize=11)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(0.9, 900)
ax.set_xlabel("$n$")
ax.set_ylabel("$a_n$")
save(fig)
