import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

k = np.arange(1, 13)
fig, ax = plt.subplots(figsize=(5.4, 3.3))
ax.bar(k, 1 / k, width=0.55, color=BLUE)
ax.axhline(0.15, color=RED, ls="--")
ax.text(12.4, 0.18, r"$\delta$", color=RED, ha="right")
ax.set_xticks(k)
ax.set_xlabel("$k$")
ax.set_ylabel("$1/k$")
save(fig)
