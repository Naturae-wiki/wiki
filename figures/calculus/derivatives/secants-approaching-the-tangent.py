"""Secants of y = x^2 through (1, 1) and the tangent there (slopes 4, 3, 2)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.0, 4.4))
x = np.linspace(-0.6, 3.2, 100)
ax.plot(x, x**2, color=INK, lw=2.2)
for b, col, ls in ((3, OCHRE, "--"), (2, BLUE, "-.")):
    m = (b**2 - 1) / (b - 1)
    t = np.array([0.4, b + 0.25])
    ax.plot(t, 1 + m * (t - 1), color=col, ls=ls, lw=1.6)
    ax.plot(b, b**2, "o", color=col, ms=6)
t = np.array([0.0, 3.2])
ax.plot(t, 1 + 2 * (t - 1), color=RED, lw=2)
ax.plot(1, 1, "o", color=INK, ms=7)
ax.text(2.05, 6.6, "secant, slope 4", color=OCHRE, ha="right")
ax.annotate("secant, slope 3", (1.7, 3.1), (2.0, 1.2), color=BLUE,
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8))
ax.text(2.7, 3.4, "tangent, slope 2", color=RED)
ax.text(3.12, 10.0, "$y=x^2$", color=INK, ha="right")
ax.set_xlim(-0.6, 4.1); ax.set_ylim(-1.6, 10.6)
ax.set_xticks([0, 1, 2, 3]); ax.set_yticks([0, 1, 4, 9])
ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
save(fig)
