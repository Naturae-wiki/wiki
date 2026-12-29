"""Norwegian cyclone model: four stages, plan view, northern hemisphere (sketch)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from matplotlib.patches import Polygon


def smooth(pts, n=22):
    """Smooth curve through the control points (quadratic or cubic Bezier)."""
    p = np.array(pts, float)
    t = np.linspace(0, 1, n)[:, None]
    if len(p) == 3:
        return (1 - t)**2 * p[0] + 2 * t * (1 - t) * p[1] + t**2 * p[2]
    return (1 - t)**3 * p[0] + 3 * t * (1 - t)**2 * p[1] + 3 * t**2 * (1 - t) * p[2] + t**3 * p[3]


def front(ax, c, kinds, side=1, n=4, s=0.2, color=INK):
    """Line with triangles (t) and half-discs (o); side=1 puts them to the left of the direction of drawing."""
    ax.plot(c[:, 0], c[:, 1], color=color, lw=2)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
    for i in range(n):
        q = d[-1] * (i + 0.5) / n
        p = np.array([np.interp(q, d, c[:, k]) for k in (0, 1)])
        p2 = np.array([np.interp(q + 0.03, d, c[:, k]) for k in (0, 1)])
        u = (p2 - p) / np.hypot(*(p2 - p))
        kind = kinds[i % len(kinds)]
        sd = side if kind in "to" else -side
        v = sd * np.array([-u[1], u[0]])
        if kind.lower() == "t":
            xy = [p - s * 0.8 * u, p + s * 0.8 * u, p + 1.5 * s * v]
        else:
            w = np.linspace(0, np.pi, 7)
            xy = [p + s * (np.cos(k) * u + np.sin(k) * v) for k in w]
        ax.add_patch(Polygon(xy, color=RED if kind.lower() == "o" else BLUE, lw=0))


def isobars(ax, low, radii):
    w = np.linspace(0, 2 * np.pi, 25)
    for r in radii:
        ax.plot(low[0] + 1.25 * r * np.cos(w), low[1] + r * np.sin(w), color=INK, lw=0.8, alpha=0.6)


fig, axs = plt.subplots(2, 2, figsize=(9, 6.3))
for ax, t in zip(axs.flat, ["1  Polar front", "2  Wave", "3  Mature", "4  Occlusion"]):
    ax.set(xlim=(-3, 3), ylim=(-2, 2), xticks=[], yticks=[])
    ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_visible(True)
    ax.set_title(t, loc="left", fontsize=11)

a, b, c, d = axs.flat
front(a, np.array([[-3, 0], [3, 0.0]]) * np.ones((2, 1)), "tO", side=-1, n=6)
a.text(0, 1.0, "cold", ha="center"); a.text(0, -1.2, "warm", ha="center")
arrow(a, (1.2, 0.65), (-2.4, 0), color=BLUE, lw=1.4)
arrow(a, (-1.2, -0.75), (2.4, 0), color=RED, lw=1.4)

L = (0, 0.35)
isobars(b, L, [0.55])
front(b, smooth([L, (-0.8, -0.1), (-3, -0.55)]), "t", side=1, n=5)
front(b, smooth([L, (1.0, 0.1), (3, 0.0)]), "o", side=1, n=5)
b.text(0, 0.5, "L", ha="center", fontsize=13, fontweight="bold")
b.text(-1.5, 1.2, "cold", ha="center"); b.text(0.5, -1.1, "warm", ha="center")

L = (-0.2, 0.55)
isobars(c, L, [0.45, 0.85, 1.25])
front(c, smooth([L, (-0.2, -0.8), (-2.1, -2.0)]), "t", side=1, n=5)
front(c, smooth([L, (1.2, 0.35), (2.7, -0.65)]), "o", side=1, n=5)
c.text(-0.2, 0.72, "L", ha="center", fontsize=13, fontweight="bold")
c.text(0.75, -1.25, "warm", ha="center")
c.text(-2.2, 0.4, "cold", ha="center"); c.text(2.4, 1.0, "cool", ha="center")

L = (-0.7, 0.75)
P = (1.1, 0.0)
isobars(d, L, [0.35, 0.65, 0.95, 1.2])
front(d, smooth([L, (0.35, 1.0), P]), "to", side=1, n=5)
front(d, smooth([P, (0.9, -1.0), (-0.6, -2.0)]), "t", side=1, n=5)
front(d, smooth([P, (1.9, -0.2), (2.9, -0.95)]), "o", side=1, n=3)
d.text(-0.75, 0.82, "L", ha="center", fontsize=13, fontweight="bold")
d.text(1.75, -1.55, "warm", ha="center"); d.text(-2.2, -0.9, "cold", ha="center")
fig.tight_layout()
save(fig)
