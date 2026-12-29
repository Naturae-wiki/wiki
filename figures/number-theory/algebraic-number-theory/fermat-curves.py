import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5, 5))
s = np.linspace(0, np.pi / 2, 100)
for n, c in [(2, BLUE), (3, GREEN), (4, RED)]:
    ax.plot(np.cos(s) ** (2 / n), np.sin(s) ** (2 / n), color=c, lw=2, label=f"$x^{n}+y^{n}=1$")
for a, b, c in [(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17), (20, 21, 29), (21, 20, 29)]:
    assert a * a + b * b == c * c
    ax.plot(a / c, b / c, "o", color=BLUE, ms=5)
ax.annotate(r"$(\frac{3}{5},\frac{4}{5})$", (0.6, 0.8), xytext=(-34, -14), textcoords="offset points", color=BLUE)
ax.plot([1, 0], [0, 1], "s", color=INK, ms=6, zorder=5, clip_on=False)
ax.set(xlim=(0, 1.08), ylim=(0, 1.08), xlabel="$x$", ylabel="$y$")
ax.set_aspect("equal")
ax.legend(loc="lower left", frameon=False)
save(fig)
