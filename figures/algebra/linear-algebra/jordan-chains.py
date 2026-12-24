import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.8, 3.4))
for k, y, col in ((3, 1, BLUE), (2, 0, RED)):
    for j in range(1, k + 1):
        ax.plot(j, y, "o", ms=9, color=col)
        arrow(ax, (j - 0.12, y), (-0.74, 0), col, lw=1.6)
    ax.text(0.1, y, r"$\vec 0$", ha="right", va="center", color=INK)
for j in (1, 2, 3):
    ax.text(j, 1.18, rf"$\vec e_{j}$", ha="center", color=BLUE)
for j in (1, 2):
    ax.text(j, 0.18, rf"$\vec f_{j}$", ha="center", color=RED)
for j, lab in ((1, r"$\ker N$"), (2, r"$\ker N^2$"), (3, r"$\ker N^3$")):
    y = -0.12 - 0.3 * j
    ax.plot([0.8, j + 0.2], [y, y], color=OCHRE, lw=2)
    ax.text(j + 0.3, y, lab + f", dimension {(2, 4, 5)[j - 1]}", va="center", color=OCHRE)
ax.set_xlim(-0.2, 5)
ax.set_ylim(-1.2, 1.5)
ax.axis("off")
save(fig)
