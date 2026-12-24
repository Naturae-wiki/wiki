"""Integral test: upper and lower rectangles for f(x) = 1/x."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

f = lambda x: 1 / x
x = np.linspace(0.85, 7, 120)
n = np.arange(1, 7)
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.bar(n, f(n), width=1, align="edge", facecolor="none", edgecolor=RED, lw=1.4,
       label=r"heights $f(1),f(2),\dots$")
ax.bar(n, f(n + 1), width=1, align="edge", facecolor=BLUE, alpha=0.3, edgecolor=BLUE, lw=1,
       label=r"heights $f(2),f(3),\dots$")
ax.plot(x, f(x), color=INK, lw=2, label=r"$f(x)=1/x$")
ax.set(xlim=(0.6, 7.3), ylim=(0, 1.2), xlabel="$x$", xticks=range(1, 8))
ax.legend(loc="upper right", frameon=False)
save(fig)
