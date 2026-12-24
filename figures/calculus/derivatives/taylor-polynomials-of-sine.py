import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from math import factorial

fig, ax = plt.subplots(figsize=(7, 4.2))
x = np.linspace(-7, 7, 160)
ax.axhline(0, color=INK, lw=0.6)
ax.plot(x, np.sin(x), color=INK, lw=3)
for n, col, pos in [(1, OCHRE, (2.0, 2.45)), (3, GREEN, (2.35, -2.5)),
                    (5, BLUE, (4.35, 2.45)), (7, RED, (4.9, -2.5))]:
    y = sum((-1)**k * x**(2 * k + 1) / factorial(2 * k + 1) for k in range((n + 1) // 2))
    y[np.abs(y) > 3] = np.nan
    ax.plot(x, y, color=col, lw=1.6)
    ax.text(*pos, f"$P_{n}$", color=col, ha="right" if n == 1 else "left")
ax.set_ylim(-3, 3)
ax.set_xlim(-7, 7)
ax.set_xlabel("$x$")
save(fig)
