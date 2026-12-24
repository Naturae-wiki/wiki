import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

x = np.linspace(0, 3, 150)
c = next(r.real for r in np.roots([1, 0, -3, -5]) if abs(r.imag) < 1e-9)

fig, ax = plt.subplots(figsize=(6.2, 4))
ax.axhline(0, color=INK, lw=0.7)
ax.plot(x, x**3 - 3 * x, color=BLUE)
ax.plot([0, c], [5, 5], color=OCHRE, ls="--", lw=1.3)
ax.plot([c, c], [0, 5], color=OCHRE, ls="--", lw=1.3)
ax.plot(c, 5, "o", color=OCHRE)
ax.plot([1, 3], [-2, 18], "o", color=RED)
ax.text(0.1, 5.5, "$y = 5$", color=OCHRE)
ax.text(c, -1.5, "$c$", color=OCHRE, ha="center")
ax.text(1, -4.1, "minimum", color=RED, ha="center")
ax.text(2.88, 17.5, "maximum", color=RED, ha="right")
ax.set_xlim(0, 3.1)
ax.set_ylim(-5, 20)
ax.set_xlabel("$x$")
ax.set_ylabel("$f(x)$")
save(fig)
