import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

primes = [0, 2, 3, 5, 7, 11]
rows = [(r"$\mathbb{Z}$", lambda p: True),
        (r"$\mathbb{Z}[1/6]$", lambda p: p == 0 or 6 % p != 0),
        (r"$\mathbb{Z}_{(5)}$", lambda p: p in (0, 5))]
fig, ax = plt.subplots(figsize=(6.4, 2.7))
for r, (name, ok) in enumerate(rows):
    y = -r
    ax.plot([-.3, 5.3], [y, y], color=INK, lw=.7, alpha=.5, zorder=0)
    ax.text(-.7, y, name, ha="right", va="center", fontsize=14)
    ax.text(5.55, y, "..." if r < 2 else "none further", va="center", fontsize=10)
    for x, p in enumerate(primes):
        if ok(p):
            ax.plot(x, y, "o", color=BLUE, ms=11)
        else:
            ax.plot(x, y, "x", color=RED, ms=9, mew=2)
for x, p in enumerate(primes):
    ax.text(x, .45, f"$({p})$", ha="center", fontsize=12)
ax.set(xlim=(-2, 7), ylim=(-2.4, .9))
ax.axis("off")
save(fig)
