import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from matplotlib.patches import Circle, PathPatch, Rectangle
from matplotlib.path import Path as MPath
from scipy.spatial import Voronoi
from naturae import plt, np, INK, save

rng = np.random.default_rng(4)
SHADES = np.array(["#f3efe8", "#d9cfc0", "#b9a890", "#6d6358"])


def grains(ax, n, lw):
    p = rng.random((n, 2))
    for _ in range(3):  # Lloyd-like relaxation with mirrored points, so cells are even in size
        q = np.vstack([p, p * [-1, 1], p * [1, -1], [2, 0] + p * [-1, 1], [0, 2] + p * [1, -1]])
        v = Voronoi(q)
        cells = [np.round(v.vertices[v.regions[v.point_region[i]]], 3) for i in range(n)]
        p = np.array([c.mean(0) for c in cells])
    shade = rng.integers(0, 4, n)
    for k in range(4):  # one compound path per shade keeps the file small
        polys = [MPath(np.vstack([c, c[:1]]), closed=True) for c, j in zip(cells, shade) if j == k]
        ax.add_patch(PathPatch(MPath.make_compound_path(*polys), fc=SHADES[k], ec=INK, lw=lw))


fig, axes = plt.subplots(1, 5, figsize=(8.6, 2.0))
names = ["phaneritic", "aphanitic", "porphyritic", "glassy", "vesicular"]
for i, name in enumerate(names):
    ax = axes[i]
    if i == 0:
        grains(ax, 18, 0.6)
    elif i in (1, 2, 4):
        grains(ax, 80, 0.25)
    else:
        ax.add_patch(Rectangle((0, 0), 1, 1, color="#4a443f", lw=0))
        for k in range(4):
            u = np.linspace(0, 1, 7)
            ax.plot(u, 0.16 + 0.22 * k + 0.04 * np.sin(5 * u + k), color="#a79d92", lw=0.8)
    if i == 2:
        for x, y, w, h, ang in [(0.12, 0.55, 0.36, 0.22, 15), (0.55, 0.15, 0.30, 0.2, -20), (0.62, 0.68, 0.24, 0.2, 30)]:
            ax.add_patch(Rectangle((x, y), w, h, angle=ang, fc="white", ec=INK, lw=1))
    if i == 4:
        for x, y, r in [(0.2, 0.75, 0.12), (0.55, 0.6, 0.16), (0.85, 0.82, 0.08), (0.25, 0.3, 0.14),
                        (0.62, 0.2, 0.1), (0.87, 0.42, 0.09), (0.45, 0.9, 0.06)]:
            ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1))
    ax.add_patch(Rectangle((0, 0), 1, 1, fill=False, ec=INK, lw=1.2))
    ax.set(xlim=(0, 1), ylim=(0, 1), title=name)
    ax.title.set_fontsize(10.5)
    ax.set_aspect("equal")
    ax.axis("off")
fig.tight_layout()
save(fig)
# Round path coordinates, join lines and drop glyph comments to keep the SVG light
svg = Path(__file__).with_suffix(".svg")
text = re.sub(r'(?<= d=")[^"]*', lambda m: re.sub(r"-?\d+\.\d+", lambda n: f"{float(n[0]):.1f}", m[0]), svg.read_text())
svg.write_text(re.sub(r"\n *", "\n", re.sub(r"<!-- .*? -->", "", text)).replace(" \nL ", "L"))
