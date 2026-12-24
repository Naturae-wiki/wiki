"""Atwood machine and block-on-table system. Used by content/mechanics/newtonian-dynamics/connected-bodies.md.

Run: python figures/mechanics/newtonian-dynamics/connected-bodies.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 3.6))
a1.add_patch(plt.Circle((0, 2), 0.3, fc="none", ec=INK))
a1.plot([-0.3, -0.3], [2, 0.9], color=INK, lw=1)
a1.plot([0.3, 0.3], [2, 1.3], color=INK, lw=1)
a1.add_patch(plt.Rectangle((-0.5, 0.4), 0.4, 0.5, fc="#e8e2d8", ec=INK))
a1.add_patch(plt.Rectangle((0.15, 1.0), 0.3, 0.3, fc="#e8e2d8", ec=INK))
a1.text(-0.48, 0.55, "$m_1$")
a1.text(0.17, 1.08, "$m_2$", fontsize=9)
arrow(a1, (-0.65, 0.9), (0, -0.5), RED)
a1.text(-1.0, 0.5, "$a$", color=RED)
arrow(a1, (0.6, 1.0), (0, 0.5), RED)
a1.text(0.65, 1.3, "$a$", color=RED)
a1.text(-0.52, 1.4, "$T$")
a1.text(0.36, 1.6, "$T$")
a2.add_patch(plt.Rectangle((-1.5, 0), 1.6, 1.0, fc="none", ec=INK))
a2.add_patch(plt.Rectangle((-1.2, 1.0), 0.5, 0.35, fc="#e8e2d8", ec=INK))
a2.add_patch(plt.Circle((0.2, 1.17), 0.15, fc="none", ec=INK))
a2.plot([-0.7, 0.2], [1.32, 1.32], color=INK, lw=1)
a2.plot([0.35, 0.35], [1.17, 0.45], color=INK, lw=1)
a2.add_patch(plt.Rectangle((0.2, 0.05), 0.3, 0.4, fc="#e8e2d8", ec=INK))
a2.text(-1.15, 1.1, "$m_1$")
a2.text(0.55, 0.2, "$m_2$")
a2.text(-0.35, 1.4, "$T$")
a2.text(0.42, 0.7, "$T$")
arrow(a2, (-1.2, 1.55), (0.5, 0), RED)
a2.text(-1.02, 1.63, "$a$", color=RED)
arrow(a2, (0.88, 0.55), (0, -0.5), RED)
a2.text(0.83, 0.62, "$a$", color=RED)
for ax in (a1, a2):
    ax.set_xlim(-1.6, 1.0)
    ax.set_ylim(0, 2.4)
    bare(ax)
save(fig)
