import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.4, 4.2))
x = np.linspace(-0.8, 0.8, 120)
ax.axvspan(-0.25, 0.25, color=OCHRE, alpha=0.15, lw=0)
y = np.poly1d([1.0])
for n, c in ((1, OCHRE), (2, GREEN), (3, BLUE)):
    q = (y * y).integ()
    y = q + 1.0
    ax.plot(x, y(x), color=c, lw=1.6, label=f"$y_{n}$")
ax.plot(x, 1 / (1 - x), color=RED, lw=2.2, label="$1/(1-x)$")
ax.plot([0], [1], "o", color=INK, ms=5)
ax.set_xlim(-0.8, 0.8)
ax.set_ylim(0, 4)
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
ax.legend(loc="upper left", frameon=False)
save(fig)
