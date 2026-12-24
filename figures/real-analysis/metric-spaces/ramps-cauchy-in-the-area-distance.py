import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.6, 3.6))
for n, c in ((2, BLUE), (4, GREEN), (8, OCHRE), (16, RED)):
    ax.plot([0, 0.5, 0.5 + 1 / n, 1], [0, 0, 1, 1], color=c, label=rf"$f_{{{n}}}$")
ax.set_xlabel("$t$")
ax.set_xticks([0, 0.5, 1], ["0", "1/2", "1"])
ax.set_yticks([0, 1])
ax.set_ylim(-0.05, 1.1)
ax.legend(loc="upper left", frameon=False)
save(fig)
