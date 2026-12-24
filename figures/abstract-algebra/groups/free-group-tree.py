import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}
edges = {"a": [], "b": []}
points = [(0.0, 0.0)]
place = {"": (0.0, 0.0)}
level = [""]
for depth in range(4):
    new = []
    for w in level:
        for s, (dx, dy) in STEP.items():
            if w and s == INV[w[-1]]:
                continue
            x, y = place[w]
            q = (x + dx * 0.47 ** depth, y + dy * 0.47 ** depth)
            place[w + s] = q
            edges[s.lower()].append(((x, y), q))
            points.append(q)
            new.append(w + s)
    level = new
assert len(points) == 1 + 4 + 12 + 36 + 108

fig, ax = plt.subplots(figsize=(5.6, 5.6))
for g, color in (("a", BLUE), ("b", RED)):
    xs, ys = [], []
    for p, q in edges[g]:
        xs += [p[0], q[0], np.nan]
        ys += [p[1], q[1], np.nan]
    ax.plot(xs, ys, color=color, lw=1.3)
P = np.array(points[:17])
ax.plot(P[:, 0], P[:, 1], "o", color=INK, ms=4, zorder=3)
for w, name, d, ha, va in (("", "$1$", (0.05, 0.05), "left", "bottom"),
                           ("a", "$a$", (0.05, 0.05), "left", "bottom"),
                           ("A", "$a^{-1}$", (-0.05, 0.05), "right", "bottom"),
                           ("b", "$b$", (0.05, 0.05), "left", "bottom"),
                           ("B", "$b^{-1}$", (0.05, -0.06), "left", "top"),
                           ("ab", "$ab$", (-0.03, 0.02), "right", "bottom"),
                           ("ba", "$ba$", (0.03, -0.03), "left", "top")):
    x, y = place[w]
    ax.text(x + d[0], y + d[1], name, ha=ha, va=va, fontsize=9 if len(w) == 2 else 11)
bare(ax)
save(fig)
