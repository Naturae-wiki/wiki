import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.4, 4.6))
lo, hi = -1, 4
ax.plot([lo, hi], [lo, hi], color="#8d867c", lw=1, ls="--")
for n in range(lo, hi):
    ax.plot([n, n + 1], [n + 1, n + 1], color=RED, label="rounding up" if n == lo else None)
    ax.plot([n, n + 1], [n, n], color=BLUE, label="rounding down" if n == lo else None)
    ax.plot(n, n + 1, "o", ms=5, mfc="white", mec=RED, zorder=3)
    ax.plot(n + 1, n, "o", ms=5, mfc="white", mec=BLUE, zorder=3)
for n in range(lo, hi + 1):
    ax.plot(n, n, "o", ms=5, color=INK, zorder=4)
x = 2.4
arrow(ax, (x, x), (0, np.ceil(x) - x), color=RED, lw=1.6)
arrow(ax, (x, np.floor(x)), (0, x - np.floor(x)), color=BLUE, lw=1.6)
ax.plot([x, x], [lo - .3, np.floor(x)], color=INK, lw=.8, ls=":")
ax.text(x + .08, lo - .15, "$x=2.4$")
ax.set_xlim(lo - .3, hi + .3)
ax.set_ylim(lo - .3, hi + .3)
ax.set_xticks(range(lo, hi + 1))
ax.set_yticks(range(lo, hi + 1))
ax.set_aspect("equal")
ax.set_xlabel("$x$")
ax.set_ylabel("rounded value")
ax.legend(loc="upper left", frameon=False)
save(fig)
