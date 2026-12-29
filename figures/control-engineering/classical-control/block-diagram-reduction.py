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


fig, ax = plt.subplots(figsize=(7.6, 5.6))
bare(ax)
t = dict(ha="center", va="center", fontsize=11)


def outer(y, xend, xfb):
    """Input, first junction and unity feedback path of the outer loop."""
    junction(ax, 1.0, y)
    wire(ax, [(-0.1, y), (0.83, y)])
    dot(ax, xfb, y)
    wire(ax, [(xfb, y), (xfb, y - 1.75), (1.0, y - 1.75), (1.0, y - 0.17)])
    ax.text(0.1, y + 0.28, "$R$", **t)
    ax.text(xend - 0.3, y + 0.28, "$Y$", **t)
    ax.text(0.7, y + 0.27, "+", **t)
    ax.text(0.76, y - 0.36, "−", **t)


# (a) full diagram
y = 0
outer(y, 9.6, 8.9)
block(ax, 2.2, y, "$K_p$", w=0.9)
junction(ax, 3.4, y)
block(ax, 4.5, y, "$K_a$", w=0.9)
block(ax, 5.95, y, "$G_m$", w=0.9)
block(ax, 7.9, y, "$1/s$", w=0.9)
block(ax, 5.2, y - 1.0, "$K_t$", w=0.9, h=0.7, color=BLUE)
for a, b in [(1.17, 1.75), (2.65, 3.23), (3.57, 4.05), (4.95, 5.5), (6.4, 7.45), (8.35, 9.6)]:
    wire(ax, [(a, y), (b, y)])
dot(ax, 6.9, y)
wire(ax, [(6.9, y), (6.9, y - 1.0), (5.65, y - 1.0)], color=BLUE)
wire(ax, [(4.75, y - 1.0), (3.4, y - 1.0), (3.4, y - 0.17)], color=BLUE)
ax.text(6.9, y + 0.28, r"$\Omega$", **t)
ax.text(3.1, y + 0.27, "+", **t)
ax.text(3.16, y - 0.36, "−", **t)
# (b) inner loop replaced by M
y = -3.0
outer(y, 9.6, 8.9)
block(ax, 2.2, y, "$K_p$", w=0.9)
block(ax, 5.2, y, r"$M=\dfrac{K_aG_m}{1+K_aG_mK_t}$", w=3.1, h=1.15, color=BLUE)
block(ax, 7.9, y, "$1/s$", w=0.9)
for a, b in [(1.17, 1.75), (2.65, 3.65), (6.75, 7.45), (8.35, 9.6)]:
    wire(ax, [(a, y), (b, y)])
# (c) single block
y = -6.0
block(ax, 5.0, y, r"$T=\dfrac{K_pM/s}{1+K_pM/s}$", w=3.1, h=1.15)
wire(ax, [(-0.1, y), (3.45, y)])
wire(ax, [(6.55, y), (9.6, y)])
ax.text(0.1, y + 0.28, "$R$", **t)
ax.text(9.3, y + 0.28, "$Y$", **t)
for y, s in [(0, "(a)"), (-3, "(b)"), (-6, "(c)")]:
    ax.text(-0.7, y, s, **t)
ax.set_xlim(-1.0, 9.8)
ax.set_ylim(-6.8, 0.7)
save(fig)
