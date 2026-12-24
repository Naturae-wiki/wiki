"""Ladder leaning on a frictionless wall. Used by content/mechanics/angular-momentum/static-equilibrium.md.

Run: python figures/mechanics/angular-momentum/ladder.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

th = np.radians(60)
l = 3.0
fig, ax = plt.subplots(figsize=(4.5, 3.8))
ax.plot([0, 2.2], [0, 0], color=INK, lw=2)
ax.plot([0, 0], [0, 3.0], color=INK, lw=2)
A = np.array([l * np.cos(th), 0])
B = np.array([0, l * np.sin(th)])
ax.plot([A[0], B[0]], [A[1], B[1]], color=OCHRE, lw=5)
M = (A + B) / 2
arrow(ax, M, (0, -0.9), INK)
arrow(ax, A, (0, 0.9), BLUE)
arrow(ax, A, (-0.5, 0), GREEN)
arrow(ax, B, (0.5, 0), BLUE)
ax.text(*(M + [0.05, -0.85]), "$W$")
ax.text(*(A + [0.05, 0.75]), "$N_1$", color=BLUE)
ax.text(*(A + [-0.75, 0.08]), "$f$", color=GREEN)
ax.text(*(B + [0.3, 0.1]), "$N_2$", color=BLUE)
ax.text(A[0] - 0.33, 0.1, r"$\theta$")
ax.set_xlim(-0.2, 2.3)
ax.set_ylim(-0.2, 3.0)
bare(ax)
save(fig)
