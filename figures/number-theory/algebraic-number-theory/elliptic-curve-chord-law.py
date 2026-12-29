import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.4, 4.6))
s = np.linspace(-1, 1, 161)
x = -17 ** (1 / 3) + 8 * s**2  # y = 0 at s = 0, smooth in s
y = np.sign(s) * np.sqrt(np.maximum(x**3 + 17, 0))
ax.plot(x, y, color=BLUE, lw=2)
ax.axhline(0, color=INK, lw=0.8)
x = np.array([-4.2, 5.6])
ax.plot(x, x + 5, color=OCHRE, lw=1.6)
ax.plot([4, 4], [9, -9], color=INK, lw=1.2, ls="--")
for (a, b), name, off, c in [((-2, 3), "$P$", (-16, 5), INK), ((-1, 4), "$Q$", (-14, 7), INK),
                             ((4, 9), "$R$", (9, -10), INK), ((4, -9), "$P+Q=-R$", (-68, -10), RED)]:
    assert b * b == a**3 + 17
    ax.plot(a, b, "o", color=c, ms=6, zorder=5)
    ax.annotate(name, (a, b), xytext=off, textcoords="offset points", color=c)
ax.text(1.2, -2.6, "$y^2=x^3+17$", color=BLUE)
ax.set(xlim=(-4.5, 6), ylim=(-12, 12), xlabel="$x$", ylabel="$y$")
save(fig)
