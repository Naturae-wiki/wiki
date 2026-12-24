import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

n = np.arange(1, 26)
x = (3 * n + 1) / (n + 2)
eps = 0.5
inside = n > 5 / eps - 2

fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.axhspan(3 - eps, 3 + eps, color=OCHRE, alpha=0.18, lw=0)
ax.axhline(3, color=INK, lw=1.2)
ax.plot(n[~inside], x[~inside], "o", color=RED, ms=5)
ax.plot(n[inside], x[inside], "o", color=BLUE, ms=5)
ax.axvline(9, color=INK, lw=0.9, ls="--")
ax.text(9.3, 1.45, "$N = 9$")
ax.text(25.8, 3.07, "$L = 3$", ha="right")
ax.text(1, 3.54, r"$L + \varepsilon$")
ax.text(1, 2.55, r"$L - \varepsilon$")
ax.set_xlim(0, 26)
ax.set_ylim(1.2, 3.7)
ax.set_xlabel("$n$")
ax.set_ylabel("$x_n$")
save(fig)
