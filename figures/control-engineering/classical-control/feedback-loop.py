import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save


def block(ax, x, y, text, w=1.3, h=0.8, color=INK):
    """Rectangle centred on (x, y)."""
    ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, fill=False, ec=color, lw=1.6))
    ax.text(x, y, text, ha="center", va="center", fontsize=11, color=color)


def junction(ax, x, y, r=0.17):
    """Summing junction."""
    ax.add_patch(plt.Circle((x, y), r, fill=False, ec=INK, lw=1.6))


def wire(ax, pts, color=INK, tip=True):
    """Polyline of signal flow with an arrowhead on its last segment."""
    pts = np.array(pts, float)
    if tip:
        ax.plot(*pts[:-1].T, color=color, lw=1.4)
        arrow(ax, pts[-2], pts[-1] - pts[-2], color=color, lw=1.4)
    else:
        ax.plot(*pts.T, color=color, lw=1.4)


def dot(ax, x, y):
    """Take-off point."""
    ax.plot([x], [y], "o", color=INK, ms=5)


fig, ax = plt.subplots(figsize=(7.6, 2.9))
bare(ax)
junction(ax, 1.2, 0)
block(ax, 3.0, 0, "controller\n$C(s)$", w=1.6, h=0.95)
junction(ax, 5.0, 0)
block(ax, 6.6, 0, "plant\n$G(s)$", w=1.4, h=0.95)
block(ax, 4.6, -1.8, "sensor\n$H(s)$", w=1.4, h=0.95)
wire(ax, [(-0.1, 0), (1.03, 0)])
wire(ax, [(1.37, 0), (2.2, 0)])
wire(ax, [(3.8, 0), (4.83, 0)])
wire(ax, [(5.0, 1.2), (5.0, 0.17)], color=RED)
wire(ax, [(5.17, 0), (5.9, 0)])
wire(ax, [(7.3, 0), (9.2, 0)])
dot(ax, 8.2, 0)
wire(ax, [(8.2, 0), (8.2, -1.8), (5.3, -1.8)])
junction(ax, 2.6, -1.8)
wire(ax, [(3.9, -1.8), (2.77, -1.8)])
wire(ax, [(2.6, -2.85), (2.6, -1.97)], color=OCHRE)
wire(ax, [(2.43, -1.8), (1.2, -1.8), (1.2, -0.17)])
t = dict(ha="center", va="center", fontsize=11)
ax.text(0.2, 0.28, "$R$", **t)
ax.text(1.75, 0.28, "$E$", **t)
ax.text(4.3, 0.28, "$U$", **t)
ax.text(8.8, 0.28, "$Y$", **t)
ax.text(5.15, 1.0, "$D$ disturbance", color=RED, ha="left", va="center", fontsize=10)
ax.text(2.8, -2.7, "$N$ sensor noise", color=OCHRE, ha="left", va="center", fontsize=10)
for x, y, s in [(0.87, 0.27, "+"), (0.95, -0.38, "−"), (4.7, 0.27, "+"), (5.27, 0.33, "+"),
                (2.95, -1.55, "+"), (2.35, -2.15, "+")]:
    ax.text(x, y, s, **t)
ax.set_xlim(-0.3, 9.4)
ax.set_ylim(-3.0, 1.35)
save(fig)
