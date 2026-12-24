"""T-section of the worked example, to scale (mm)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, bare, save

fig, a = plt.subplots(figsize=(6, 4.3))
a.add_patch(plt.Rectangle((-60, 120), 120, 20, fc="#e5cdc7", ec=INK, lw=1))
a.add_patch(plt.Rectangle((-10, 0), 20, 120, fc="#c9d8e3", ec=INK, lw=1))
a.plot([-85, 100], [95, 95], color=BLUE, ls="-.", lw=1.4)
a.text(-88, 95, "centroidal axis", color=BLUE, ha="right", va="center")
a.plot([0, 0], [130, 60], "o", color=INK, ms=5)
a.text(-88, 130, "flange 120 × 20", ha="right", va="center")
a.text(-88, 60, "web 20 × 120", ha="right", va="center")


def dim(x, y0, y1, s):
    a.annotate("", (x, y0), (x, y1), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.1, shrinkA=0, shrinkB=0))
    a.text(x + 4, (y0 + y1) / 2, s, color=RED, va="center")


for y in (130, 60):
    a.plot([0, 82], [y, y], color=INK, lw=0.6, ls=":")
dim(75, 95, 130, "35"); dim(75, 60, 95, "35")
a.plot([10, 125], [0, 0], color=INK, lw=0.6, ls=":")
dim(110, 0, 95, "95"); a.plot([100, 118], [95, 95], color=BLUE, ls="-.", lw=1.4)
a.set_xlim(-185, 135); a.set_ylim(-8, 150); bare(a)
save(fig)
