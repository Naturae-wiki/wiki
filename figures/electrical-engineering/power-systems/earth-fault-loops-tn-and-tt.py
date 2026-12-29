import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

from matplotlib.patches import Rectangle, Ellipse


def line(ax, pts, **kw):
    kw = {"color": INK, "lw": 1.6, "solid_capstyle": "round", **kw}
    ax.plot(*zip(*pts), **kw)


def earth(ax, x, y):
    for i, w in enumerate((0.28, 0.18, 0.08)):
        line(ax, [(x - w, y - 0.09 * i), (x + w, y - 0.09 * i)], lw=1.4)


def resistor(ax, x, y, vertical=True):
    w, h = (0.22, 0.6) if vertical else (0.6, 0.22)
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec=INK, lw=1.4, zorder=3))


def common(ax, title):
    ax.text(0, 4.45, title, fontsize=12)
    ax.add_patch(plt.Circle((0.6, 2.1), 0.33, fc="white", ec=INK, lw=1.6, zorder=3))
    ax.text(0.6, 2.1, "~", ha="center", va="center", fontsize=15, zorder=4)
    line(ax, [(0.6, 2.43), (0.6, 3.4), (7.2, 3.4)], color=RED, lw=2.6)   # line conductor
    line(ax, [(0.6, 1.77), (0.6, 0.55)])
    line(ax, [(0.6, 1.4), (7.2, 1.4)], lw=1.2)                         # neutral
    ax.text(2.1, 3.5, "L", ha="center")
    ax.text(2.1, 1.5, "N", ha="center")
    ax.add_patch(Rectangle((2.9, 3.28), 0.7, 0.24, fc="white", ec=INK, lw=1.4, zorder=3))
    ax.text(3.25, 3.62, "breaker", ha="center")
    ax.add_patch(Ellipse((4.5, 2.4), 0.45, 2.7, fill=False, ec=BLUE, lw=2, ls="--", zorder=4))
    ax.text(4.5, 3.85, "RCD", ha="center", color=BLUE)
    ax.add_patch(Rectangle((6.5, 0.95), 1.9, 2.9, fill=False, ec=INK, lw=2.4))
    ax.text(8.55, 3.5, "metal case")
    line(ax, [(7.2, 3.4), (7.2, 1.4)], lw=1.2)
    resistor(ax, 7.2, 2.4)
    line(ax, [(7.2, 3.4), (7.75, 3.65), (7.7, 3.3), (8.36, 3.4)], color=RED, lw=2.6)

    ax.set_xlim(-0.6, 11.2)


fig, (a, b) = plt.subplots(2, 1, figsize=(6.4, 6.6))
common(a, "TN: case joined to the source")
earth(a, 0.6, 0.55)
line(a, [(8.4, 1.15), (8.75, 1.15), (8.75, 0.7), (0.6, 0.7)], color=RED, lw=2.6)
a.text(3.1, 0.83, "PE", ha="center")
a.text(8.95, 2.3, "272 A\ncase at 67 V", va="center")
a.set_ylim(0.1, 4.8)
common(b, "TT: case joined to its own electrode")
line(b, [(8.4, 1.15), (8.75, 1.15), (8.75, 0.0)], color=RED, lw=2.6)
line(b, [(0.6, 0.55), (0.6, 0.0)], color=RED, lw=2.6)
for x in (8.75, 0.6):
    resistor(b, x, -0.1)
    line(b, [(x, -0.4), (x, -0.75)], color=RED, lw=2.6)
    earth(b, x, -0.75)
line(b, [(0.6, -1.15), (8.75, -1.15)], color=RED, lw=2, ls=(0, (2, 2)))
b.text(4.7, -1.05, "return through the ground", ha="center", va="bottom")
b.text(0.85, -0.1, "5 Ω", va="center")
b.text(9.0, -0.1, "50 Ω", va="center")
b.text(8.95, 2.3, "4.2 A\ncase at 209 V", va="center")
b.set_ylim(-1.35, 4.8)
for ax in (a, b):
    bare(ax)
fig.tight_layout()
save(fig)
