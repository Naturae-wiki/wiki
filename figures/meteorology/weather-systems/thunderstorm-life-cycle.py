import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

GREY = "#d9d4cc"


def blob(ax, pts):
    """Closed Catmull-Rom curve through pts: the cloud outline."""
    P = np.array(pts, float)
    n, out = len(P), []
    for i in range(n):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]
        for t in np.linspace(0, 1, 5)[:-1]:
            out.append(0.5 * (2*b + (c - a)*t + (2*a - 5*b + 4*c - d)*t**2 + (3*b - a - 3*c + d)*t**3))
    out = np.array(out)
    ax.fill(out[:, 0], out[:, 1], fc=GREY, ec=INK, lw=1)


def rain(ax, x0, x1, y0, slant=0.0):
    for x in np.linspace(x0, x1, 6):
        ax.plot([x, x + slant], [y0, 0.15], color=INK, lw=0.9, ls=":")


fig, axes = plt.subplots(1, 4, figsize=(10, 3.7), sharey=True, width_ratios=[1, 1, 1, 1.5])
tower = [(-2.4, 1.3), (-2.7, 3), (-2.2, 5), (-1.3, 6.6), (0, 7.2), (1.4, 6.5), (2.2, 5), (2.6, 3), (2.4, 1.3), (0, 1.2)]
anvil = [(-2.4, 1.3), (-2.7, 4), (-2.6, 8), (-4.3, 10), (-4.6, 11.2), (0, 11.8), (4.6, 11.2), (4.3, 10), (2.6, 8),
         (2.7, 4), (2.4, 1.3), (0, 1.2)]
faded = [(-1.8, 4.6), (-2.2, 6.5), (-2.4, 8.2), (-4.4, 10), (-4.6, 11.2), (0, 11.6), (4.6, 11.2), (4.4, 10), (2.4, 8.2),
         (2.2, 6.5), (1.8, 4.6), (0, 4.2)]
sheared = [(-3.4, 1.3), (-3.6, 3), (-2.8, 6), (-1.6, 8.6), (-2.2, 10.4), (0.5, 12), (5, 11.6), (9.4, 11.3), (9.2, 10.1),
           (5.5, 9.6), (3.8, 7.5), (2.6, 4), (1.6, 1.3), (-1, 1.2)]
U = dict(color=RED, lw=2.2)
D = dict(color=BLUE, lw=2.2, linestyle="--")

ax = axes[0]
blob(ax, tower)
for x in (-1.1, 0, 1.1):
    arrow(ax, (x, 0.5), (0, 4.8), **U)
ax.set_title("developing", fontsize=10)
ax = axes[1]
blob(ax, anvil)
for x in (-1.9, -0.9):
    arrow(ax, (x, 0.5), (0, 8.8), **U)
rain(ax, 0.4, 2.2, 5)
for x in (0.9, 1.8):
    arrow(ax, (x, 5.5), (0, -4.9), **D)
arrow(ax, (2.3, 0.35), (2.3, 0), **D)
arrow(ax, (0.3, 0.35), (-2.6, 0), **D)
ax.set_title("mature", fontsize=10)
ax = axes[2]
blob(ax, faded)
rain(ax, -1.4, 1.4, 4.4)
for x in (-0.8, 0.8):
    arrow(ax, (x, 6), (0, -5.3), **D)
arrow(ax, (1.2, 0.35), (3.4, 0), **D)
arrow(ax, (-1.2, 0.35), (-3.4, 0), **D)
ax.set_title("dissipating", fontsize=10)
ax = axes[3]
blob(ax, sheared)
arrow(ax, (-3.2, 0.5), (4.6, 9.3), **U)
arrow(ax, (-2.0, 0.5), (4.4, 8.4), **U)
rain(ax, 3.1, 6.2, 8.6, 0.0)
for x in (3.7, 5.1):
    arrow(ax, (x, 6.6), (0, -6), **D)
arrow(ax, (5.6, 0.35), (3.4, 0), **D)
arrow(ax, (3.2, 0.35), (-3.6, 0), **D)
for y, L in ((1.5, 0.5), (4.5, 1.6), (7.5, 2.6), (10.5, 3.6)):
    arrow(ax, (-9.2, y), (L, 0), color=INK, lw=1.3)
ax.text(-9.4, 12.2, "wind", fontsize=9)
ax.set_title("mature, in wind shear", fontsize=10)
for a in axes:
    a.set_xlim(-5, 5)
    a.set_ylim(0, 13)
    a.set_xticks([])
    a.grid(False)
    a.axhline(0, color=INK, lw=1.5)
    for s in ("top", "right", "left"):
        a.spines[s].set_visible(False)
    a.tick_params(left=False)
axes[3].set_xlim(-9.6, 10)
axes[0].set_yticks([0, 4, 8, 12])
axes[0].set_ylabel("height (km)")
fig.tight_layout()
save(fig)
