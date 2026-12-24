import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.8))
for n, c in ((1, BLUE), (2, GREEN), (4, RED)):
    a.fill_between([0, 1 / n], 0, n, color=c, alpha=0.2, lw=0)
    a.plot([0, 1 / n, 1 / n], [n, n, 0], color=c)
    a.text(1 / n - 0.015, n - 0.12, f"$n = {n}$", color=c, va="top", ha="right")
x = np.linspace(0.2, 1.2, 80)
a.plot(x, 1 / x, color=INK, lw=1, ls="--")
a.text(0.74, 1.5, "$1/x$", color=INK)
a.set_xlim(0, 1.3)
a.set_ylim(0, 4.6)
a.text(1.17, 4.2, "(a)")
x = np.unique(np.concatenate([np.linspace(0, 0.1, 60), np.linspace(0.1, 1, 80)]))
for n, c in ((3, BLUE), (10, GREEN), (40, RED)):
    b.plot(x, n * x / (1 + (n * x) ** 2), color=c)
b.axhline(0.5, color=INK, lw=1, ls="--")
b.text(0.6, 0.515, "ceiling $1/2$", color=INK)
b.set_xlim(0, 1)
b.set_ylim(0, 0.62)
for px, py, n, c in ((0.68, 0.425, 3, BLUE), (0.42, 0.25, 10, GREEN), (0.2, 0.03, 40, RED)):
    b.text(px, py, f"$n = {n}$", color=c)
b.text(0.92, 0.57, "(b)")
for ax in (a, b):
    ax.set_xlabel("$x$")
fig.tight_layout()
save(fig)
