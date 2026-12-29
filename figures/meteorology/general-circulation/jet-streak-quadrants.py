"""Four-quadrant picture of a jet streak, northern hemisphere, seen from above."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

from matplotlib.patches import Ellipse
fig, ax = plt.subplots(figsize=(7.0, 3.3))
for w, h, a in ((8, 2.2, 0.12), (5.2, 1.4, 0.2), (2.4, 0.7, 0.3)):
    ax.add_patch(Ellipse((0, 0), w, h, facecolor=BLUE, alpha=a, edgecolor=BLUE))
arrow(ax, (-5.2, 0), (10.4, 0), lw=2.2)
ax.text(5.3, 0, "wind", va="center", fontsize=10.5)
arrow(ax, (-2.6, -1.0), (0, 2.0), color=RED)
arrow(ax, (2.6, 1.0), (0, -2.0), color=RED)
for x, y, s, c in ((-2.6, 1.75, "convergence aloft: sinking", INK), (-2.6, -1.75, "divergence aloft: RISING", RED),
                   (2.6, 1.75, "divergence aloft: RISING", RED), (2.6, -1.75, "convergence aloft: sinking", INK)):
    ax.text(x, y, s, ha="center", va="center", fontsize=10, color=c)
ax.text(-2.6, 2.35, "ENTRANCE (air speeds up)", ha="center", fontsize=9.5)
ax.text(2.6, 2.35, "EXIT (air slows down)", ha="center", fontsize=9.5)
ax.text(-6.6, 1.0, "cold side\n(low pressure)", ha="center", va="center", fontsize=9.5)
ax.text(-6.6, -1.0, "warm side", ha="center", va="center", fontsize=9.5)
ax.set_xlim(-8, 6.6)
ax.set_ylim(-2.2, 2.8)
bare(ax)
save(fig)
