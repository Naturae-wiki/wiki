"""Work of a constant force as F d cos theta. Used by content/mechanics/work-and-energy/work.md.

Run: python figures/mechanics/work-and-energy/work-component.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5.5, 2.8))
th = np.radians(35)
ax.add_patch(plt.Rectangle((-0.4, 0), 0.8, 0.5, fc="#e8e2d8", ec=INK))
ax.plot([-1, 3.4], [0, 0], color=INK)
arrow(ax, (0.4, 0.25), (1.6 * np.cos(th), 1.6 * np.sin(th)), RED)
arrow(ax, (0.4, 0.25), (1.6 * np.cos(th), 0), RED, linestyle=":")
arrow(ax, (-0.4, -0.35), (3.4, 0), BLUE)
ax.text(1.3, 1.15, r"$\vec F$", color=RED)
ax.text(1.8, 0.2, r"$F\cos\theta$", color=RED)
ax.text(1.2, -0.6, r"displacement $\vec d$", color=BLUE)
ax.text(0.85, 0.32, r"$\theta$")
ax.set_xlim(-1, 3.4)
ax.set_ylim(-0.8, 1.5)
bare(ax)
save(fig)
