import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save
basin = [(1, 1), (4, 0), (8, 0.5), (10, 3), (9, 6), (6, 7.5), (3, 7), (0.5, 4)]
gauges = np.array([(4.5, 1.8), (2.5, 5.5), (5.2, 6.3), (7.8, 5.0)])
rain = [38, 62, 74, 66]


def clip(poly, n, c):
    """Part of the polygon where n.x <= c."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        fp, fq = np.dot(n, p) - c, np.dot(n, q) - c
        if fp <= 0:
            out.append(p)
        if fp * fq < 0:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.2, 3.7))
bare(ax)
for i, (g, c) in enumerate(zip(gauges, [OCHRE, GREEN, BLUE, RED])):
    cell = basin
    for j, h in enumerate(gauges):
        if j != i:
            cell = clip(cell, h - g, (h @ h - g @ g) / 2)
    ax.add_patch(plt.Polygon(cell, fc=c, alpha=0.25, lw=0))
    ax.add_patch(plt.Polygon(cell, fc="none", ec=INK, lw=1))
    ax.plot(*g, "o", color=INK, ms=4)
    ax.text(g[0] + 0.2, g[1] - 0.15, f"{i + 1}: {rain[i]} mm", fontsize=9, va="top", ha="center")
ax.add_patch(plt.Polygon(basin, fc="none", ec=INK, lw=2))
ax.plot([0.2, 2.2], [-0.5, -0.5], color=INK, lw=2)
ax.text(1.2, -0.7, "2 km", ha="center", va="top", fontsize=9)
ax.set_xlim(0, 10.4)
ax.set_ylim(-1.5, 7.8)

t = np.arange(0, 61, 10)
depth = 1200 / (t + 10) ** 0.8 * t / 60
blocks = np.diff(depth)
order = [4, 2, 0, 1, 3, 5]  # largest in third place, then alternately after and before
bx.bar(t[:-1], blocks[order] * 6, width=10, align="edge", color=BLUE, alpha=0.6, edgecolor=INK)
bx.set_xlabel("time (min)")
bx.set_ylabel("intensity (mm/h)")
bx.set_xlim(0, 60)
bx.set_ylim(0, 120)
fig.tight_layout()
save(fig)
