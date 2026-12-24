import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4), sharey=True)
x = np.linspace(0, 1, 80)
for ax, n in zip(axes, (5, 20)):
    g = np.linspace(0, 1, n + 1)
    lo, hi = g[:-1] ** 2, g[1:] ** 2  # x^2 increases: inf on the left, sup on the right
    ax.bar(g[:-1], lo, 1 / n, align="edge", color=BLUE, alpha=0.35, lw=0)
    ax.bar(g[:-1], hi, 1 / n, align="edge", facecolor="none", edgecolor=RED, lw=0.9)
    ax.plot(x, x**2, color=INK, lw=2)
    ax.text(0.05, 0.93, f"$n={n}$", fontsize=12)
    ax.text(0.05, 0.81, f"$U={hi.sum()/n:.3f}$", color=RED, fontsize=11)
    ax.text(0.05, 0.69, f"$L={lo.sum()/n:.3f}$", color=BLUE, fontsize=11)
    ax.set_xlabel("$x$")
    ax.set_xticks([0, 0.5, 1])
    ax.set_xlim(0, 1.02)
    ax.set_ylim(0, 1.04)
axes[0].set_ylabel("$f(x)=x^2$")
fig.tight_layout()
save(fig)
