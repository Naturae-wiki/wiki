import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5, 4.8))
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(0, color=INK, lw=0.6)
x = np.linspace(-3, np.log(5), 120)
ax.plot(x, np.exp(x), color=RED)
ax.plot(np.exp(x), x, color=BLUE)
ax.plot([-3, 5], [-3, 5], "--", color=INK, lw=1)
e = np.e
ax.plot([1, e], [e, 1], "o", color=INK, ms=5)
ax.text(1.2, e, "$(1,e)$", ha="left", va="center")
ax.text(e + 0.1, 0.85, "$(e,1)$", ha="left", va="top")
ax.text(1.3, 4.6, "$e^x$", color=RED, ha="right", va="center")
ax.text(4.5, 1.7, r"$\ln x$", color=BLUE, ha="center", va="bottom")
ax.set_xlim(-3, 5)
ax.set_ylim(-3, 5)
ax.set_aspect("equal")
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
save(fig)
