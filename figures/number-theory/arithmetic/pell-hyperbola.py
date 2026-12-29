import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6, 4.4))
ax.set_xticks(range(0, 21)); ax.set_yticks(range(0, 14))
ax.set_xticklabels([k if k % 5 == 0 else "" for k in range(0, 21)])
ax.set_yticklabels([k if k % 5 == 0 else "" for k in range(0, 14)])
ax.grid(color=INK, lw=.4, alpha=.2)
u = np.linspace(0, 3.6, 120)
ax.plot(np.cosh(u), np.sinh(u)/np.sqrt(2), color=RED, lw=1.3)
ax.plot(np.sinh(u), np.cosh(u)/np.sqrt(2), color=BLUE, lw=1.3, ls="--")
P = [(x, y) for x in range(19) for y in range(14) if x*x - 2*y*y == 1]
M = [(x, y) for x in range(19) for y in range(14) if x*x - 2*y*y == -1]
ax.plot(*zip(*P), "o", color=RED, ms=6)
ax.plot(*zip(*M), "o", color=BLUE, ms=6)
for x, y in P:
    ax.text(x + .4, y - .6 if y else .08, f"$({x},{y})$", color=RED)
for x, y in M:
    ax.text(x - .35, y + .4, f"$({x},{y})$", color=BLUE, ha="right")
ax.set_xlim(-1.6, 20); ax.set_ylim(-.6, 13.6); ax.set_aspect("equal")
ax.set_xlabel(r"$x$"); ax.set_ylabel(r"$y$")
save(fig)
