import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

primes = [2, 3, 5, 7, 11, 13]
fig, ax = plt.subplots(figsize=(6.8, 3.6))
for i, p in enumerate(primes):
    roots = [r for r in range(p) if (r * r + 1) % p == 0]
    ax.plot([i, i], [0, 1.05], color="#b9b2a8", lw=.8, ls=":")
    ax.plot(i, 0, "o", color=INK, ms=6)
    ax.text(i, -.3, f"$({p})$", ha="center", va="center")
    if p == 2:
        ax.plot(i, 1.8, "o", color=RED, ms=7)
        ax.plot(i, 1.8, "o", mfc="none", mec=RED, ms=15, mew=1.5)
        ax.text(i, 1.35, f"$x={roots[0]}$", ha="center", va="center", color=RED)
    elif roots:
        for r, y in zip(roots, (1.4, 2.2)):
            ax.plot(i, y, "o", color=BLUE, ms=7)
            ax.text(i + .13, y, f"$x={r}$", ha="left", va="center", color=BLUE)
    else:
        ax.plot(i, 1.8, "s", color=OCHRE, ms=9)
        ax.text(i, 1.35, rf"$\mathbb{{F}}_{{{p * p}}}$", ha="center", va="center", color=OCHRE)
ax.plot([-.5, 5.6], [0, 0], color=INK, lw=1, zorder=0)
ax.text(-.65, 0, r"Spec $\mathbb{Z}$", ha="right", va="center")
ax.text(-.65, 1.8, r"Spec $\mathbb{Z}[i]$", ha="right", va="center")
ax.axis("off")
ax.set_xlim(-1.8, 5.8)
ax.set_ylim(-.6, 2.6)
save(fig)
