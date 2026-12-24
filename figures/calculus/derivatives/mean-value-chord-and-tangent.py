import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

f = lambda x: x**3 - x
a, b = 0.0, 2.0
c = 2 / np.sqrt(3)
m = (f(b) - f(a)) / (b - a)
x = np.linspace(a, b, 120)
fig, ax = plt.subplots(figsize=(6, 4.2))
ax.plot(x, f(x), color=INK, lw=2.2)
ax.plot([a, b], [f(a), f(b)], color=BLUE, ls="--", lw=1.8)
t = np.array([c - 0.6, c + 0.75])
ax.plot(t, f(c) + m * (t - c), color=RED, lw=1.8)
ax.plot([a, b], [f(a), f(b)], "o", color=BLUE)
ax.plot([c], [f(c)], "o", color=RED)
ax.plot([c, c], [-2, f(c)], color=RED, lw=0.9, ls=":")
ax.text(0.72, 2.75, "chord, slope 3", color=BLUE, ha="right")
ax.text(1.62, 1.0, "tangent, slope 3", color=RED)
ax.set_xticks([0, c, 2], ["$a=0$", "$c$", "$b=2$"])
ax.set_yticks([0, 2, 4, 6])
ax.set_xlim(-0.1, 2.25)
ax.set_ylim(-2, 6.6)
ax.set_xlabel("$x$")
ax.set_ylabel("$f(x)$")
save(fig)
