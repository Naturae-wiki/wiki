import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

f = lambda x: x**2 / 4
x = np.linspace(-2.3, 3.8, 120)
fig, ax = plt.subplots(figsize=(5.8, 4))
ax.plot(x, f(x), color=INK, lw=2.2)
ax.plot([-1, 3], [f(-1), f(3)], "o-", color=RED, lw=1.8)
t = np.array([0.3, 3.8])
ax.plot(t, t - 1, color=BLUE, lw=1.8)
ax.plot(2, f(2), "o", color=BLUE)
ax.plot([1, 1], [f(1), 1.25], ls=":", color=INK, lw=1.4)
ax.plot([1, 1], [f(1), 1.25], ".", color=INK)
ax.text(0.85, 1.38, "chord", color=RED, ha="right")
ax.text(2.2, 0.85, "tangent at $x=2$", color=BLUE)
ax.text(-2.05, 1.35, "$f(x)=x^2/4$", color=INK)
ax.set_xlabel("$x$")
ax.set_xlim(-2.4, 4.0)
ax.set_ylim(-0.8, 3.8)
save(fig)
