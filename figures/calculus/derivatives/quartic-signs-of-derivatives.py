import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

f = lambda x: x**4 - 4 * x**3
fig, ax = plt.subplots(figsize=(6, 4.4))
ax.axhline(0, color=INK, lw=0.7)
for lo, hi, col in [(-1.3, 0, BLUE), (0, 2, RED), (2, 4.35, BLUE)]:
    x = np.linspace(lo, hi, 60)
    ax.plot(x, f(x), color=col, lw=2.4)
ax.plot([0, 2], [f(0), f(2)], "o", color=INK)
ax.plot([3], [f(3)], "s", color=GREEN)
ax.text(0.1, 2.2, "$(0,0)$")
ax.text(1.85, -17.5, "$(2,-16)$", ha="right")
ax.text(3, -32.5, "$(3,-27)$", color=GREEN, ha="center")
ax.set_xlabel("$x$")
ax.set_ylabel("$f(x)$")
ax.set_xticks(range(-1, 5))
ax.set_ylim(-36, 24)
save(fig)
