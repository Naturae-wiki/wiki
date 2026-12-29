import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

p, q = 11, 7
fig, ax = plt.subplots(figsize=(6.4, 4.2))
points = [(x, y) for x in range(1, (p + 1) // 2) for y in range(1, (q + 1) // 2)]
below = [(x, y) for x, y in points if p * y < q * x]
above = [(x, y) for x, y in points if p * y > q * x]
ax.plot([0, p / 2, p / 2, 0, 0], [0, 0, q / 2, q / 2, 0], color=INK, lw=1)
ax.plot([0, p / 2], [0, q / 2], color=INK, lw=1)
ax.plot(*zip(*below), "o", color=BLUE, ms=4.5)
ax.plot(*zip(*above), "o", color=RED, ms=4.5)
ax.text(p / 2 + 0.15, 1.2, f"{len(below)} below", color=BLUE, va="center")
ax.text(1.5, q / 2 + 0.22, f"{len(above)} above", color=RED, ha="center")
ax.text(p / 2 + 0.1, q / 2 + 0.05, r"$(\frac{11}{2}, \frac{7}{2})$", va="bottom")
ax.set_xticks(range(0, 6))
ax.set_yticks(range(0, 4))
ax.set_xlim(0, 6.9)
ax.set_ylim(0, 4.1)
ax.set_aspect("equal")
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
ax.grid(False)
save(fig)
