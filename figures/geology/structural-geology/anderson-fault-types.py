"""The three Andersonian fault types."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 3, figsize=(9.6, 2.9))


def section(ax, dip, slip, title):
    """Vertical section; slip > 0 moves the hanging wall (right) up the plane."""
    d = np.radians(dip)
    u = np.array([np.cos(d), np.sin(d)])  # the plane rises to the right: hanging wall on the left
    H, W = 1.0, 2.0
    def x(y): return y / np.tan(d)
    for y in (-.55, -.1, .35):
        ax.plot([x(y), W], [y, y], color=OCHRE, lw=3)
        yy = y + slip * u[1]
        if abs(yy) < H:
            ax.plot([-W, x(yy)], [yy, yy], color=OCHRE, lw=3)
    ax.plot([x(-H), x(H)], [-H, H], color=INK, lw=2)
    ax.plot([-W, W, W, -W, -W], [-H, -H, H, H, -H], color=INK, lw=.8)
    n = np.array([-u[1], u[0]])
    s = np.sign(slip)
    for side, c in ((1, s), (-1, -s)):
        p = side * .17 * n - c * .38 * u
        arrow(ax, p, c * .76 * u, color=INK, lw=1.6)
    ax.text(-1.9, .76, "hanging wall", fontsize=8.5)
    ax.text(1.92, -.9, "footwall", fontsize=8.5, ha="right")
    ax.set_title(title, fontsize=11)


section(axs[0], 60.5, -.42, "normal: section, dip 60°")
section(axs[1], 29.5, .42, "thrust: section, dip 30°")
ax = axs[2]
d = np.radians(29.5)
ax.plot([-2, 2, 2, -2, -2], [-1, -1, 1, 1, -1], color=INK, lw=.8)
u = np.array([np.cos(d), np.sin(d)])
n = np.array([-u[1], u[0]])
ax.plot([-1 / np.tan(d), 1 / np.tan(d)], [-1, 1], color=INK, lw=2)
for x0 in (-1.2, .1, 1.4):  # fences running up the map, shifted along the fault
    yf = x0 * np.tan(d)
    q = np.array([x0, yf]) + .275 * u
    ax.plot([q[0], q[0]], [max(q[1], -1), 1], color=OCHRE, lw=3)
    q = np.array([x0, yf]) - .275 * u
    ax.plot([q[0], q[0]], [-1, min(q[1], 1)], color=OCHRE, lw=3)
for side in (1, -1):
    arrow(ax, side * .17 * n - side * .38 * u, side * .76 * u, color=INK, lw=1.6)
ax.set_title("strike-slip: map view", fontsize=11)
for ax, big, small, mid in zip(axs, "vhh", "hvv", (r"$\sigma_2$ out of page", r"$\sigma_2$ out of page", r"$\sigma_2$ out of page")):
    for kind, name, L in ((big, r"$\sigma_1$", .62), (small, r"$\sigma_3$", .32)):
        c = RED if name[-2] == "1" else BLUE
        for s in (1, -1):
            if kind == "v":
                arrow(ax, (0, s * (1.08 + L)), (0, -s * L), color=c, lw=2.2)
            else:
                arrow(ax, (s * (2.08 + L), 0), (-s * L, 0), color=c, lw=2.2)
        ax.text(*((.15, 1.12 + L / 2) if kind == "v" else (2.12, .2)), name, color=c, fontsize=11, va="center")
    ax.text(-.25, -1.35, mid, fontsize=8.5, ha="right")
    ax.set(xlim=(-2.8, 2.8), ylim=(-1.75, 1.75))
    bare(ax)
fig.tight_layout()
save(fig)
