"""1/(1+x^2) and partial sums of its power series at 0, radius of convergence 1."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7.4, 3.8))
ax.axvspan(-1, 1, color=GREEN, alpha=0.1, lw=0)
x = np.linspace(-2, 2, 121)
ax.plot(x, 1 / (1 + x**2), color=INK, lw=2.4, label=r"$1/(1+x^2)$")
x = np.linspace(-1.4, 1.4, 171)
for deg, col in [(4, OCHRE), (8, BLUE), (16, RED)]:
    y = sum((-1) ** n * x ** (2 * n) for n in range(deg // 2 + 1))
    m = y <= 2.6
    ax.plot(x[m], y[m], color=col, lw=1.4, label=f"degree {deg}")
ax.set(xlim=(-2, 2), ylim=(0, 2), xlabel="$x$", xticks=[-2, -1, 0, 1, 2])
ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.6), frameon=False)
fig.tight_layout()
save(fig)
