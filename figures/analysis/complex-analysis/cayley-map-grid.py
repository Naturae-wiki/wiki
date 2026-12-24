import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Lines of the upper half-plane and their images under T(z) = (z - i)/(z + i).
def T(z):
    return (z - 1j) / (z + 1j)

fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.7))
s = np.tan(np.linspace(-np.pi / 2 + 0.01, np.pi / 2 - 0.01, 120))
for y in (0.25, 0.5, 1, 2):
    a.plot([-3, 3], [y, y], color=BLUE, lw=1.4)
    w = T(s * (1 + y) + 1j * y)
    b.plot(w.real, w.imag, color=BLUE, lw=1.4)
h = np.tan(np.linspace(0, np.pi / 2 - 0.01, 80))
for x in (-2, -1, 0, 1, 2):
    a.plot([x, x], [0, 3.5], color=RED, lw=1.4, ls="--")
    w = T(x + 1j * h * np.hypot(1, x))
    b.plot(w.real, w.imag, color=RED, lw=1.4, ls="--")
a.plot([-3, 3], [0, 0], color=INK, lw=2.4)
c = np.exp(1j * np.linspace(0, 2 * np.pi, 121))
b.plot(c.real, c.imag, color=INK, lw=2.4)
a.plot(0, 1, "o", color=INK, ms=6)
b.plot(0, 0, "o", color=INK, ms=6)
for x, lab in ((-1, "$-1$"), (0, "$0$"), (1, "$1$")):
    a.text(x, -0.15, lab, ha="center", va="top")
b.text(-1.07, 0, "$T(0)$", ha="right", va="center")
b.text(0, -1.07, "$T(1)$", ha="center", va="top")
b.text(0, 1.07, "$T(-1)$", ha="center", va="bottom")
b.text(1.07, 0, r"$T(\infty)$", ha="left", va="center")
a.text(0.12, 1.12, "$i$")
bare(a)
bare(b)
a.set_ylim(-0.7, 3.6)
b.set_xlim(-1.5, 1.5)
b.set_ylim(-1.3, 1.3)
save(fig)
