import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 3, figsize=(8.4, 3.3), sharey=True)
u = np.linspace(-1, 1, 81)


def branch(ax, a, b, f):
    """Draw y^2 = f(x) for a <= x <= b, with points crowded near the ends."""
    x = (a + b) / 2 + (b - a) / 2 * np.sin(np.pi * u / 2)
    y = np.sqrt(np.maximum(f(x), 0))
    ax.plot(x, y, color=RED)
    ax.plot(x, -y, color=RED)


branch(axs[0], -1, 0, lambda x: x**3 - x)
branch(axs[0], 1, 1.9, lambda x: x**3 - x)
t = np.linspace(-1.62, 1.62, 121)
axs[1].plot(t**2 - 1, t * (t**2 - 1), color=RED)
s = np.linspace(-1.36, 1.36, 121)
axs[2].plot(s**2, s**3, color=RED)
for ax, lab in zip(axs, ("smooth: $y^2=x^3-x$", "node: $y^2=x^3+x^2$", "cusp: $y^2=x^3$")):
    ax.axhline(0, color=INK, lw=0.6)
    ax.axvline(0, color=INK, lw=0.6)
    ax.set(xlim=(-1.4, 2.1), ylim=(-2.7, 2.7), xlabel=lab)
for ax in axs[1:]:
    ax.plot(0, 0, "o", color=INK, ms=5)
axs[0].set_ylabel("$y$")
fig.tight_layout()
save(fig)
