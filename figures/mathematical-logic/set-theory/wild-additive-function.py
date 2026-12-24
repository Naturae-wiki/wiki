import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from fractions import Fraction as F

pairs = set()
for d in (2, 3, 4):
    for i in range(-2 * d, 2 * d + 1):
        for j in range(-3 * d, 3 * d + 1):
            p, q = F(i, d), F(j, d)
            if abs(float(p) + float(q) * 2 ** 0.5) <= 2:
                pairs.add((p, q))
xy = np.array([(float(p) + float(q) * 2 ** 0.5, float(p)) for p, q in sorted(pairs)])
fig, ax = plt.subplots(figsize=(5, 5))
ax.plot([-2, 2], [-2, 2], color=RED, lw=1.8)
ax.plot(xy[:, 0], xy[:, 1], "o", color=BLUE, ms=2.6, mew=0)
ax.set_xlabel("$x$")
ax.set_ylabel("$f(x)$")
ax.set_xticks(range(-2, 3))
ax.set_yticks(range(-2, 3))
ax.set_aspect("equal")
save(fig)
