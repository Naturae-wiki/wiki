"""Several paths between A and B. Used by content/mechanics/work-and-energy/conservative-forces.md.

Run: python figures/mechanics/work-and-energy/path-independence.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5, 3.2))
A, B = np.array([0, 0]), np.array([3, 1.5])
t = np.linspace(0, 1, 100)
ax.plot(A[0] + 3 * t, A[1] + 1.5 * t, color=BLUE)
ax.plot(3 * t, 1.5 * t + 1.2 * np.sin(np.pi * t), color=RED)
ax.plot(3 * t, 1.5 * t - 0.8 * np.sin(np.pi * t) + 0.3 * np.sin(3 * np.pi * t), color=GREEN)
for P, lab in [(A, "$A$"), (B, "$B$")]:
    ax.plot(*P, "o", color=INK)
    ax.text(P[0] - 0.25 if lab == "$A$" else P[0] + 0.1, P[1] + 0.1, lab)
ax.text(1.95, -0.4, r"$W_1 = W_2 = W_3$")
ax.set_xlim(-0.4, 3.4)
ax.set_ylim(-0.9, 2.3)
bare(ax)
save(fig)
