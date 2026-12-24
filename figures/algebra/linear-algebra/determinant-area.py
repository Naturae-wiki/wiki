import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A = np.array([[3, 1], [1, 2]])
Q = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]).T
fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.3))
for ax, M, names, area in ((axes[0], np.eye(2), ("$e_1$", "$e_2$"), "1"),
                           (axes[1], A, ("$u$", "$v$"), f"{np.linalg.det(A):.0f}")):
    P = M @ Q
    ax.axhline(0, color=INK, lw=0.6)
    ax.axvline(0, color=INK, lw=0.6)
    ax.fill(P[0], P[1], facecolor=OCHRE, alpha=0.25)
    ax.plot(P[0], P[1], color=OCHRE, lw=1.2)
    arrow(ax, (0, 0), M[:, 0], RED)
    arrow(ax, (0, 0), M[:, 1], BLUE)
    ax.text(M[0, 0] + 0.12, M[1, 0] - 0.28, names[0], color=RED)
    ax.text(M[0, 1] - 0.12, M[1, 1] + 0.1, names[1], color=BLUE, ha="right")
    c = M @ [0.5, 0.5]
    ax.text(c[0], c[1], area, ha="center", va="center")
    bare(ax)
    ax.set_xlim(-0.7, 4.3)
    ax.set_ylim(-0.6, 3.3)
save(fig)
