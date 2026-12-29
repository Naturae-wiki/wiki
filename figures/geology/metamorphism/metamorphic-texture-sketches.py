"""Sketches of four textures: slate, schist, gneiss and granofels."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

rng = np.random.default_rng(4)
fig, axs = plt.subplots(1, 4, figsize=(8.4, 2.7))


def flakes(ax, n, length, lw, y0=0.0, y1=1.0, jitter=0.0):
    x = rng.uniform(0, 1 - length, n)
    y = rng.uniform(y0, y1, n)
    d = rng.normal(0, jitter, n)
    seg_x = np.column_stack([x, x + length, np.full(n, np.nan)]).ravel()
    seg_y = np.column_stack([y, y + d, np.full(n, np.nan)]).ravel()
    ax.plot(seg_x, seg_y, color=INK, lw=lw, solid_capstyle="round")


flakes(axs[0], 115, 0.06, 0.7, 0.01, 0.99, 0.002)
flakes(axs[1], 55, 0.2, 1.8, 0.03, 0.97, 0.012)
axs[1].add_patch(plt.Circle((0.55, 0.5), 0.085, fc=RED, ec=INK, zorder=5))
for y0, y1 in [(0.0, 0.16), (0.36, 0.5), (0.72, 0.86)]:
    axs[2].add_patch(plt.Rectangle((0, y0), 1, y1 - y0, fc=INK, alpha=0.35, ec="none"))
    flakes(axs[2], 9, 0.2, 2, y0 + 0.02, y1 - 0.02, 0.008)
# interlocking grains: Voronoi cells of jittered points
from scipy.spatial import Voronoi
g = np.arange(-1, 7)
p = np.array([[(i + 0.5 * (j % 2)) / 5, j / 5] for i in g for j in g]) + rng.normal(0, 0.025, (64, 2))
v = Voronoi(p)
walls = []
for a, b in v.ridge_vertices:
    if a >= 0 and b >= 0:
        q = v.vertices[[a, b]]
        if (np.abs(q - 0.5) < 0.75).any():
            walls += [q, [[np.nan, np.nan]]]
axs[3].plot(*np.vstack(walls).T, color=INK, lw=1.2)
names = ["slate", "schist", "gneiss", "granofels"]
notes = ["aligned flakes,\ntoo small to see", "aligned visible mica,\nlarger garnet", "light and dark layers\nover 5 mm thick", "interlocking grains,\nno alignment"]
for ax, n, t in zip(axs, names, notes):
    ax.set(xlim=(0, 1), ylim=(0, 1), xticks=[], yticks=[], title=n)
    ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_visible(True)
    ax.set_xlabel(t, fontsize=9)
fig.tight_layout()
save(fig)
