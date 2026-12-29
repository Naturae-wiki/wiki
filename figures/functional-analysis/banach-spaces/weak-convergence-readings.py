import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

n = np.arange(1, 21)
fig, ax = plt.subplots(figsize=(6, 3.4))
ax.plot(n, np.ones(n.size), "s", color=RED, ms=5)
ax.plot(n, 1 / n, "o", color=BLUE, ms=5)
ax.vlines(n, 0, 1 / n, color=BLUE, lw=1)
ax.text(12, 1.06, r"norm of $e_n$", color=RED)
ax.text(12, 0.17, r"reading $f_y(e_n)=1/n$", color=BLUE)
ax.set_xlabel(r"$n$")
ax.set_xticks([1, 5, 10, 15, 20])
ax.set_ylim(0, 1.2)
save(fig)
