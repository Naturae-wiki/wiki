import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from math import gcd
fig, ax = plt.subplots(figsize=(6.6, 4.6))
t = np.linspace(0, 2 * np.pi, 120)
ax.plot(np.cos(t), np.sin(t), color=INK, lw=0.9, ls="--")
style = {1: (INK, "o"), 2: (INK, "s"), 3: (GREEN, "^"), 4: (BLUE, "D"), 6: (OCHRE, "v"), 12: (RED, "o")}
seen = set()
for k in range(12):
    d = 12 // gcd(k, 12)
    z = np.exp(2j * np.pi * k / 12)
    c, m = style[d]
    if d == 12:
        ax.plot([0, z.real], [0, z.imag], color=c, lw=1.1)
    ax.plot(z.real, z.imag, m, color=c, ms=9 if d == 12 else 8)
    s = "1" if k == 0 else (r"$\zeta$" if k == 1 else rf"$\zeta^{{{k}}}$")
    ax.text(1.2 * z.real, 1.2 * z.imag, s, ha="center", va="center", fontsize=13)
for i, d in enumerate((1, 2, 3, 4, 6, 12)):
    c, m = style[d]
    ax.plot(1.75, 0.8 - 0.32 * i, m, color=c, ms=8)
    n = sum(12 // gcd(k, 12) == d for k in range(12))
    ax.text(1.9, 0.8 - 0.32 * i, f"order {d}: {n}", va="center")
ax.set_xlim(-1.35, 2.9)
bare(ax)
save(fig)
