"""Taylor polynomials of sin x, and the flat function exp(-1/x^2) with its zero Taylor series."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from math import factorial

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.5))
x = np.linspace(-7, 7, 141)
a.plot(x, np.sin(x), color=INK, lw=2.4, label=r"$\sin x$")
for deg, col in [(1, OCHRE), (5, BLUE), (9, RED)]:
    y = sum((-1) ** n * x ** (2 * n + 1) / factorial(2 * n + 1) for n in range((deg + 1) // 2))
    m = abs(y) <= 2.3
    a.plot(x[m], y[m], color=col, lw=1.4, label=f"degree {deg}")
a.set(xlim=(-7, 7), ylim=(-2.2, 3.9), xlabel="$x$")
a.legend(loc="upper center", frameon=False, ncol=2)
x = np.linspace(-3, 3, 150)          # even number of points: 0 is not a node
b.plot(x, np.exp(-1 / x**2), color=INK, lw=2.4, label=r"$e^{-1/x^2}$")
b.axhline(0, color=RED, lw=1.8, ls="--", label="its Taylor series at 0")
b.set(xlim=(-3, 3), ylim=(-0.1, 1.35), xlabel="$x$")
b.legend(loc="upper center", frameon=False)
fig.tight_layout()
save(fig)
