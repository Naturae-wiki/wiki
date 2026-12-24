"""Hyperbolic sine and cosine with e^x/2; catenary against its osculating parabola."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.8))
x = np.linspace(-2.2, 2.2, 120)
a.plot(x, np.cosh(x), color=BLUE)
a.plot(x, np.sinh(x), color=RED, ls="--")
a.plot(x, np.exp(x) / 2, color=INK, lw=1.2, ls=":")
a.axhline(0, color=INK, lw=0.7)
a.axvline(0, color=INK, lw=0.7)
a.text(-1.35, 2.6, r"$\cosh x$", color=BLUE)
a.text(-1.25, -2.6, r"$\sinh x$", color=RED)
a.text(-2.2, 0.35, r"$e^x/2$")
a.set_xlabel("$x$")
a.set_ylim(-4.6, 4.8)
x = np.linspace(-2, 2, 120)
b.plot(x, np.cosh(x), color=BLUE)
b.plot(x, 1 + x**2 / 2, color=OCHRE, ls="--")
b.plot([-2, 2], np.cosh([-2, 2]), "o", color=INK, ms=6)
b.text(1.62, 3.3, "chain", color=BLUE, ha="right")
b.text(1.95, 2.35, "parabola", color=OCHRE)
b.set_xlabel("$x$")
b.set_xlim(-2.2, 3)
b.set_ylim(0, 4)
b.set_xticks([-2, -1, 0, 1, 2])
save(fig)
