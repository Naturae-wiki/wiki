import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots()
n = np.arange(1, 31)
for a, col, mk in ((1 / n, RED, "o"), (1 / n ** 2, BLUE, "s"), (0.5 ** n, GREEN, "^")):
    ax.plot(n, np.cumsum(a), color=col, marker=mk, ms=4, lw=0.8)
ax.axhline(np.pi ** 2 / 6, color=BLUE, lw=1, ls="--")
ax.axhline(1, color=GREEN, lw=1, ls="--")
ax.text(20, 3.15, "terms $1/n$", color=RED, ha="center")
ax.text(20, 1.78, "terms $1/n^2$", color=BLUE, ha="center")
ax.text(20, 0.72, "terms $1/2^n$", color=GREEN, ha="center")
ax.set(xlim=(0, 31), ylim=(0, 4.3), xlabel="number of terms $N$", ylabel="partial sum $s_N$")
save(fig)
