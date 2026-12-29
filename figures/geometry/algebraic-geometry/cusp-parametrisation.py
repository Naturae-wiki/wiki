import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.6, 4.8))
t = np.linspace(-1.62, 1.62, 121)
ax.plot(t**2, t**3, color=RED)
s = 1.5
ax.plot([-0.5, 2.75], [-0.5 * s, 2.75 * s], color=BLUE, lw=1.3)
for v in (-1.5, -1, 1, 1.5):
    ax.plot(v**2, v**3, "o", color=INK, ms=5)
ax.text(2.1, 3.45, "$(t^2,\\,t^3)$, $t=1.5$", ha="right", va="center")
ax.text(0.95, 1.9, "$y=tx$", color=BLUE, ha="right")
ax.text(1.15, 0.85, "$t=1$", ha="left", va="center")
ax.text(1.15, -0.85, "$t=-1$", ha="left", va="center")
ax.text(2.1, -3.45, "$t=-1.5$", ha="right", va="center")
ax.axhline(0, color=INK, lw=0.7)
ax.axvline(0, color=INK, lw=0.7)
ax.set(xlim=(-0.6, 3), ylim=(-4.4, 4.4), xlabel="$x$", ylabel="$y$")
save(fig)
