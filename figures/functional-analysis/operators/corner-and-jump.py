import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.5), layout="constrained")
a.plot([-1, 0, 1], [0, 1, 0], color=BLUE, label="$u$")
a.plot([-1, 0], [1, 1], color=RED, ls="--", label="$u'$")
a.plot([0, 1], [-1, -1], color=RED, ls="--")
a.set_ylim(-1.3, 1.7)
a.legend(ncol=2, loc="upper center")
a.set_xlabel("$x$")
for d, c in ((0.2, OCHRE), (0.05, RED)):
    b.plot([-0.5, -d / 2, d / 2, 0.5], [0, 0, 1, 1], color=c, label=f"width {d}")
b.legend(loc="upper left")
b.set_xlabel("$x$")
save(fig)
