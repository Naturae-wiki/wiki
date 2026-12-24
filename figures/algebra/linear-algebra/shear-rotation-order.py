import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

R = np.array([[0, -1], [1, 0]])
S = np.array([[1, 1], [0, 1]])
L = np.array([[0, 0], [2, 0], [2, 1], [1, 1], [1, 3], [0, 3], [0, 0]]).T
panels = [(np.eye(2), "tile", INK), (R @ S, "$RS$: shear, then rotate", BLUE), (S @ R, "$SR$: rotate, then shear", RED)]
fig, axes = plt.subplots(1, 3, figsize=(8.4, 3.4))
for ax, (M, name, col) in zip(axes, panels):
    P = M @ L
    ax.axhline(0, color=INK, lw=0.6)
    ax.axvline(0, color=INK, lw=0.6)
    ax.fill(P[0], P[1], facecolor=col, alpha=0.25)
    ax.plot(P[0], P[1], color=col, lw=2)
    ax.plot(0, 0, "o", color=INK, ms=5)
    bare(ax)
    ax.set_xlim(-3.5, 2.9)
    ax.set_ylim(-0.7, 4.3)
    ax.text(-0.3, -1.0, name, ha="center", va="top")
save(fig)
