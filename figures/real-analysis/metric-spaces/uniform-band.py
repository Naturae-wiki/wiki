import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6))
x = np.linspace(0, 1, 150)
a.fill_between([0, 1], [-0.25] * 2, [0.25] * 2, color=OCHRE, alpha=0.2, lw=0)
for n, c in ((2, GREEN), (6, BLUE), (30, RED)):
    a.plot(x, x**n, color=c, lw=1.8, label=f"$n={n}$")
a.set_ylim(-0.3, 1.05)
a.set_xlabel("$x$")
a.legend(loc="upper left", frameon=False)
b.fill_between(x, x**2 - 0.1, x**2 + 0.1, color=OCHRE, alpha=0.2, lw=0)
b.plot(x, x**2, color=INK, lw=1.4, ls="--", label="$f$")
b.plot(x, x**2 + np.sin(12 * x) / 12, color=RED, lw=1.8, label="$f_{12}$")
b.set_ylim(-0.3, 1.15)
b.set_xlabel("$x$")
b.legend(loc="upper left", frameon=False)
fig.tight_layout()
save(fig)
