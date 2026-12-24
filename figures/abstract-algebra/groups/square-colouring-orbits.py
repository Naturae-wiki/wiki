import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from itertools import product

# orbits of the 16 two-colourings of the corners under rotation
seen, orbits = set(), []
for c in sorted(product((0, 1), repeat=4), key=lambda c: (sum(c), tuple(-v for v in c))):
    if c in seen:
        continue
    orb = []
    while c not in orb:
        orb.append(c)
        c = c[-1:] + c[:-1]
    orbits.append(orb)
    seen.update(orb)
orbits.sort(key=lambda o: (sum(o[0]), len(o) == 2))
corners = np.array([(0, 0), (1, 0), (1, 1), (0, 1)])
fig, ax = plt.subplots(figsize=(5, 6))
for i, orb in enumerate(orbits):
    for j, c in enumerate(orb):
        p = corners + (2 * j, -1.9 * i)
        ax.plot(*np.vstack([p, p[:1]]).T, color=BLUE, lw=1.2, zorder=1)
        ax.scatter(*p.T, s=60, c=[INK if v else "white" for v in c], edgecolors=INK, zorder=2)
    ax.text(8.3, -1.9 * i + 0.5, f"size {len(orb)}", va="center", color=RED)
ax.set_xlim(-0.4, 10.2)
bare(ax)
save(fig)
