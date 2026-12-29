"""Left: section of a plate casting with its riser, to scale. Right: freezing time against modulus."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.4, 4.4), width_ratios=[1.35, 1])
ax.fill([-6, 26, 26, -6], [-4, -4, 16, 16], color=OCHRE, alpha=0.16, lw=0)
ax.plot([-6, 26], [16, 16], color=INK, lw=1)
ax.plot([-6, 26], [3, 3], color=INK, lw=0.8, ls="--")
# sprue, 1:2 taper in diameter ratio sqrt(2), runner into the left edge
c = "#c9ccd0"
ax.fill([-4.2, -1.8, -2.3, -2.3, 0, 0, -3.7, -3.7], [16, 16, 3, 2, 2, 1, 1, 3], color=c, ec=INK, lw=1)
ax.fill([0, 20, 20, 15, 15, 5, 5, 0], [0, 0, 3, 3, 13, 13, 3, 3], color=c, ec=INK, lw=1.5)
ax.fill([6.6, 13.4, 10], [13, 13, 4], color="white", ec=INK, lw=1)
ax.text(10, 1.5, "casting", ha="center", va="center", fontsize=11)
ax.annotate("riser", (6.2, 6), (1.2, 7.5), fontsize=11, arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
ax.text(-1.3, 13, "sprue", fontsize=11)
ax.text(20.2, 9.5, "sand", fontsize=11)
ax.annotate("shrinkage\ncavity", (11.5, 11.8), (16, 12.2), fontsize=10, arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
ax.plot([0, 20], [-1.4, -1.4], color=INK, lw=1, marker="|", ms=8)
ax.text(10, -3.2, "200 mm", ha="center", fontsize=10)
bare(ax)
C = 279.67/60
M = np.linspace(0, 2.3, 40)
bx.plot(M, C*M**2, color=BLUE)
for x, lab, mk, dx, dy, ha in ((10/9, "casting", "o", 0.1, -1.6, "left"), (2, "riser, 100 mm", "s", -0.1, 0.5, "right"),
                               (4/3, "riser, 67 mm", "^", -0.1, 0.8, "right")):
    bx.plot(x, C*x*x, mk, color=RED, ms=8)
    bx.text(x + dx, C*x*x + dy, lab, ha=ha, fontsize=10)
bx.set_xlim(0, 2.3)
bx.set_ylim(0, 25)
bx.set_xticks([0, 0.5, 1, 1.5, 2])
bx.set_yticks([0, 5, 10, 15, 20, 25])
bx.set_xlabel("modulus $V/A$ (cm)")
bx.set_ylabel("solidification time (min)")
fig.subplots_adjust(wspace=0.2)
save(fig)
