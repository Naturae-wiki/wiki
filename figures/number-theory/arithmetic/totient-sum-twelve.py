import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from math import gcd

n = 12
divisors = [d for d in range(1, n + 1) if n % d == 0]
fig, ax = plt.subplots(figsize=(6.4, 3.4))
for row, d in enumerate(divisors):
    ks = [k for k in range(1, n + 1) if n // gcd(k, n) == d]
    ax.plot([0.4, 12.5], [row, row], color=INK, lw=0.5, alpha=0.25)
    ax.plot(ks, [row] * len(ks), "o", color=BLUE, ms=9)
    ax.text(12.8, row, rf"$\varphi({d}) = {len(ks)}$", va="center", color=RED)
ax.set_xticks(range(1, n + 1))
ax.set_yticks(range(len(divisors)), [str(d) for d in divisors])
ax.set_xlim(0.4, 15)
ax.set_ylim(len(divisors) - 0.5, -0.5)
ax.set_xlabel("$k$")
ax.set_ylabel("denominator $d$ of $k/12$")
ax.grid(False)
save(fig)
