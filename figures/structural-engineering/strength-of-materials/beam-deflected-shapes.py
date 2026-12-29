"""Deflected shapes of four beams with the same total load, to one common scale."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save


def ar(a, p, q, **k):
    arrow(a, p, (q[0] - p[0], q[1] - p[1]), **k)

x = np.linspace(0, 1, 41)
s = np.minimum(x, 1 - x)
C = [("simply supported,\nload at midspan", s * (3 - 4 * s**2) / 48, "1/48 = 0.0208", "p", "pt"),
     ("simply supported,\nuniform load", (x - 2 * x**3 + x**4) / 24, "5/384 = 0.0130", "p", "u"),
     ("both ends fixed,\nuniform load", x**2 * (1 - x)**2 / 24, "1/384 = 0.0026", "f", "u")]
fig, ax = plt.subplots(3, 1, figsize=(7.6, 5.2))
for a, (n, v, k, e, l) in zip(ax, C):
    a.plot([0, 1], [0, 0], color=INK, lw=.8, ls=":"); a.plot(x, -v * 1000, color=BLUE, lw=2.4)
    if e == "p":
        a.plot([0, 1], [-2.2, -2.2], "^", color=INK, ms=9)
    else:
        for X in (-.012, 1):
            a.add_patch(plt.Rectangle((X, -7), .012, 14, fc="#bbb", ec=INK, lw=.8))
    if l == "pt":
        ar(a, (.5, 15), (.5, 1), color=RED, lw=2.2); a.text(.52, 9, "$W$", color=RED)
    else:
        for X in np.linspace(.05, .95, 10):
            ar(a, (X, 9), (X, 1), color=RED, lw=1)
        a.plot([.05, .95], [9, 9], color=RED, lw=1); a.text(.5, 10.5, "$W$ in total", color=RED, ha="center", va="bottom", fontsize=9)
    a.text(-.05, 0, n, ha="right", va="center", fontsize=9.5); a.text(1.05, 0, k, va="center", fontsize=9.5)
    a.set_xlim(-.38, 1.32); a.set_ylim(-24, 19); a.axis("off")
fig.tight_layout(); save(fig)
