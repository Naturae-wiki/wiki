"""Longitudinal balance of the lower part of a beam slice."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save


def ar(a, p, q, **k):
    arrow(a, p, (q[0] - p[0], q[1] - p[1]), **k)

fig, (a, c) = plt.subplots(1, 2, figsize=(8.2, 3.6))
a.add_patch(plt.Rectangle((0, -1), 1.2, 2, fc="#f1efe9", ec=INK, lw=1.2))
a.add_patch(plt.Rectangle((0, -1), 1.2, .6, fc="#e5cdc7", ec=INK, lw=1.2))
a.plot([-.75, 1.95], [0, 0], color=INK, ls="-.", lw=1)
for y in (-1, -.75, -.5, .5, .75, 1):
    d = .42 * abs(y); e = .66 * abs(y)
    if y < 0:
        ar(a, (0, y), (-d, y), color=BLUE, lw=1.2); ar(a, (1.2, y), (1.2 + e, y), color=BLUE, lw=1.2)
    else:
        ar(a, (-d, y), (0, y), color=BLUE, lw=1.2); ar(a, (1.2 + e, y), (1.2, y), color=BLUE, lw=1.2)
a.text(-.55, .2, "$M$", ha="center"); a.text(1.75, .2, r"$M+\Delta M$", ha="center")
a.text(.6, .08, "neutral axis", ha="center", fontsize=9)
a.annotate("", (0, 1.2), (1.2, 1.2), arrowprops=dict(arrowstyle="<->", color=INK, lw=.9, shrinkA=0, shrinkB=0))
a.text(.6, 1.26, r"$\Delta x$", ha="center")
a.text(.6, -.7, "part cut off", ha="center", va="center", fontsize=9)
a.set_xlim(-.95, 2.3); a.set_ylim(-1.25, 1.55)
c.add_patch(plt.Rectangle((0, -.4), 1.6, .8, fc="#e5cdc7", ec=INK, lw=1.2))
ar(c, (0, 0), (-.6, 0), color=BLUE, lw=2); ar(c, (1.6, 0), (2.5, 0), color=BLUE, lw=2)
c.text(-.35, .12, "$F$", ha="center", color=BLUE); c.text(2.1, .12, r"$F+\Delta F$", ha="center", color=BLUE)
for x in (1.5, 1.0, .5):
    ar(c, (x, .52), (x - .4, .52), color=RED, lw=1.8)
c.text(.8, .68, r"$\tau\,b\,\Delta x$", ha="center", color=RED)
c.set_xlim(-.8, 2.7); c.set_ylim(-1.1, 1.3)
bare(a); bare(c); fig.tight_layout(); save(fig)
