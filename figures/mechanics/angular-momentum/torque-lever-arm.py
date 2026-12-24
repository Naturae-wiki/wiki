"""Torque, lever arm and perpendicular component. Used by content/mechanics/angular-momentum/torque.md.

Run: python figures/mechanics/angular-momentum/torque-lever-arm.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5.5, 3.4))
O = np.array([0, 0])
r = np.array([2.2, 0.6])
th = np.radians(60)
F = 1.3 * np.array([np.cos(th + 0.27), np.sin(th + 0.27)])
ax.plot(*O, "o", color=INK)
ax.text(-0.2, -0.2, "$O$")
arrow(ax, O, r, INK)
arrow(ax, r, F, RED)
t = np.linspace(-2.2, 1.5, 2)
line = r[None, :] + t[:, None] * F / np.linalg.norm(F)
ax.plot(line[:, 0], line[:, 1], color=RED, lw=0.7, ls=":")
u = F / np.linalg.norm(F)
foot = r - np.dot(r, u) * u
ax.plot([0, foot[0]], [0, foot[1]], color=BLUE, lw=1.5)
ax.text(*(foot / 2 + [-0.2, -0.22]), "$b$", color=BLUE)
ax.text(1.1, 0.1, r"$\vec r$")
ax.text(*(r + F + [0.05, 0]), r"$\vec F$", color=RED)
ax.set_xlim(-0.6, 3.4)
ax.set_ylim(-0.6, 2.3)
bare(ax)
save(fig)
