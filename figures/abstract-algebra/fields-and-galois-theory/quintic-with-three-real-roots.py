import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

z = np.roots([1, 0, 0, 0, -4, 2])
real = np.abs(z.imag) < 1e-9
fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.7))
x = np.linspace(-1.75, 1.7, 150)
a.plot(x, x ** 5 - 4 * x + 2, color=BLUE)
a.axhline(0, color=INK, lw=0.8)
a.plot(z[real].real, 0 * z[real].real, "o", color=RED, zorder=4)
a.set_xlabel("$x$")
a.set_ylabel("$x^5-4x+2$")
b.axhline(0, color=INK, lw=0.8)
b.axvline(0, color=INK, lw=0.8)
b.plot(z[real].real, z[real].imag, "o", color=RED, ms=8)
w = z[~real]
b.plot(w.real, w.imag, "s", color=GREEN, ms=8)
b.annotate("", xy=(-0.27, -1.4), xytext=(-0.27, 1.4),
           arrowprops=dict(arrowstyle="<|-|>", color=GREEN, lw=1.5, connectionstyle="arc3,rad=0.3"))
b.text(0.12, 1.42, "not real", color=GREEN, va="center")
b.text(0.87, 0.2, "real", color=RED, ha="center")
b.set_xlim(-1.9, 1.9)
b.set_ylim(-1.8, 1.8)
b.set_aspect("equal")
b.set_xlabel("real part")
b.set_ylabel("imaginary part")
fig.tight_layout()
save(fig)
