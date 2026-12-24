import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

R = lambda x: (x**2 - x - 2) / (x - 1)
fig, ax = plt.subplots(figsize=(5.4, 4.6))
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(0, color=INK, lw=0.6)
for x in (np.linspace(-6, 0.8, 120), np.linspace(1.2, 7, 120)):
    ax.plot(x, R(x), color=BLUE)
ax.plot([-6, 7], [-6, 7], "--", color=OCHRE, lw=1.3)
ax.axvline(1, color=RED, ls="--", lw=1.3)
ax.plot([-1, 2], [0, 0], "o", color=INK, ms=5)
ax.text(1.2, 6.3, "$x=1$", color=RED, ha="left", va="center")
ax.text(-4.3, -5.2, "$y=x$", color=OCHRE, ha="left", va="center")
ax.text(5.2, 3.3, "$R(x)$", color=BLUE, ha="left", va="center")
ax.set_xlim(-6, 7)
ax.set_ylim(-7, 7)
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
save(fig)
