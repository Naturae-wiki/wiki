import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# naturality of det for Z/12 -> Z/4, on A = [[1, 2], [3, 1]]
A = np.array([[1, 2], [3, 1]])
d = int(A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0])
assert d % 12 % 4 == d % 4
fig, ax = plt.subplots(figsize=(6.4, 3.8))


def matrix(x, y, M):
    for i in (0, 1):
        for j in (0, 1):
            ax.text(x - 0.17 + 0.34 * j, y + 0.16 - 0.32 * i, str(M[i, j]), ha="center", va="center", color=RED, fontsize=13)
    for s in (-1, 1):
        ax.plot([x + s * 0.32, x + s * 0.4, x + s * 0.4, x + s * 0.32], [y + 0.33, y + 0.33, y - 0.33, y - 0.33], color=RED, lw=1.3)


for x, y, s in ((0, 2, r"$GL_2(\mathbb{Z}/12)$"), (4, 2, r"$(\mathbb{Z}/12)^{\times}$"),
                (0, 0, r"$GL_2(\mathbb{Z}/4)$"), (4, 0, r"$(\mathbb{Z}/4)^{\times}$")):
    ax.text(x, y, s, ha="center", va="center", fontsize=14)
matrix(-1.6, 2, A % 12)
matrix(-1.6, 0, A % 4)
ax.text(5.2, 2, str(d % 12), color=RED, fontsize=15, ha="center", va="center")
ax.text(5.2, 0, str(d % 4), color=RED, fontsize=15, ha="center", va="center")
for y in (0, 2):
    arrow(ax, (1.05, y), (2.0, 0), lw=1.5)
    ax.text(2.05, y + 0.2, r"$\det$", ha="center", va="center", fontsize=13)
for x in (0, 4):
    arrow(ax, (x, 1.7), (0, -1.4), lw=1.5)
    ax.text(x + 0.12, 1, "mod 4", ha="left", va="center")
ax.set_xlim(-2.1, 5.5)
ax.set_ylim(-0.5, 2.5)
bare(ax)
save(fig)
