import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from math import comb

fig, ax = plt.subplots(figsize=(6.4, 4))
x = np.linspace(0, 1, 161)
f = lambda t: abs(t - 0.5)
for n, c in ((4, OCHRE), (16, GREEN), (64, BLUE)):
    y = sum(f(k / n) * comb(n, k) * x**k * (1 - x) ** (n - k) for k in range(n + 1))
    ax.plot(x, y, color=c, lw=1.8, label=f"$B_{{{n}}}f$")
ax.plot([0, 0.5, 1], [0.5, 0, 0.5], color=RED, lw=2, label="$f$")
ax.set_xlabel("$x$")
ax.set_ylim(0, 0.52)
ax.set_xlim(0, 1)
ax.legend(loc="upper center", frameon=False)
save(fig)
