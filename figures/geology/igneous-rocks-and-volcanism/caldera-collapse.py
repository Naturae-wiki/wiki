"""Sketch of caldera collapse: full chamber, eruption with roof subsiding on ring faults, caldera with lake."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from matplotlib.patches import Ellipse

fig, axs = plt.subplots(1, 3, figsize=(8.4, 3.1))
TOP = [(-5, 0), (-2, 1.0), (-0.35, 2.1), (0, 1.9), (0.35, 2.1), (2, 1.0), (5, 0)]
for k, ax in enumerate(axs):
    drop = [0, 0.8, 1.5][k]
    if k == 0:
        surf = TOP
    else:
        surf = [(-5, 0), (-2, 1.0), (-1.95, 1.0 - drop), (-0.35, 1.15 - drop), (0.35, 1.15 - drop), (1.95, 1.0 - drop), (2, 1.0), (5, 0)]
    xs, zs = zip(*surf)
    ax.fill_between(xs, zs, -4.6, color=INK, alpha=0.1, lw=0)
    ax.plot(xs, zs, color=INK)
    h = [1.9, 1.1, 0.4][k]
    ax.add_patch(Ellipse((0, -2.2 - (1.9 - h) / 2), 4.6, h, fc=RED, alpha=0.75, ec="none"))
    if k == 0:
        ax.plot([0, 0], [-1.3, 1.9], color=RED, lw=2)
        ax.text(0, -2.2, "magma", ha="center", va="center", color="white")
    else:
        for s in (-1, 1):
            ax.plot([1.98 * s, 1.98 * s], [1.0, [0, -1.7, -2.6][k]], color=INK, ls="--", lw=1.3)
    if k == 1:
        for s in (-1, 1):
            arrow(ax, (1.98 * s, 1.0), (0.5 * s, 1.7), color=RED)
            arrow(ax, (1.1 * s, -0.2), (0, -0.9))
        ax.text(-2.25, -0.7, "ring\nfault", ha="right", va="center")
    if k == 2:
        ax.fill_between([-1.95, -0.35, 0.35, 1.95], [-0.5, -0.35, -0.35, -0.5], 0.35, color=BLUE, alpha=0.6, lw=0)
        ax.text(0, 0.55, "lake", ha="center", color=BLUE)
        ax.annotate("", (-1.95, 1.75), (1.95, 1.75), arrowprops=dict(arrowstyle="<->", color=INK))
        ax.text(0, 1.95, "caldera", ha="center")
    ax.set(xlim=(-5, 5), ylim=(-4.6, 3.1))
    ax.set_title(["1. Full chamber", "2. Eruption, roof sinks", "3. Caldera"][k])
    bare(ax)
fig.tight_layout()
save(fig)
