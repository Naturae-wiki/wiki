import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots()
f = lambda x: 4 * x / ((x - 1) ** 2 * (x ** 2 + 1))
p = lambda x: 2 / (x - 1) ** 2
q = lambda x: -2 / (x ** 2 + 1)
for i, x in enumerate((np.linspace(-4, 0.51, 100), np.linspace(1.5, 5, 90))):
    ax.plot(x, p(x), color=BLUE, ls="--", lw=1.6, label="$2/(x-1)^2$" if i == 0 else None)
    ax.plot(x, f(x), color=RED, label="$f(x)$" if i == 0 else None)
x = np.linspace(-4, 5, 150)
ax.plot(x, q(x), color=GREEN, ls="-.", lw=1.6, label="$-2/(x^2+1)$")
ax.axhline(0, color=INK, lw=0.7)
ax.axvline(1, color=INK, lw=0.9, ls=":")
ax.text(1.1, -2.4, "pole at $x=1$")
ax.set(xlim=(-4, 5), ylim=(-2.7, 6.5), xlabel="$x$", xticks=[-4, -2, 0, 2, 4])
ax.legend(loc="upper left")
save(fig)
