import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# class of a (x) b in Z/m (x) Z/n = Z/gcd(m, n), as a table
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.4), gridspec_kw=dict(width_ratios=[6, 3], wspace=0.3))
for ax, m, n in ((axs[0], 4, 6), (axs[1], 2, 3)):
    g = np.gcd(m, n)
    for a in range(m):
        for b in range(n):
            c = a * b % g
            ax.fill([b - .5, b + .5, b + .5, b - .5], [a - .5, a - .5, a + .5, a + .5],
                    fc=BLUE if c else "none", ec=INK, lw=0.8)
            ax.text(b, a, str(c), ha="center", va="center", fontsize=13, color="white" if c else INK)
    for a in range(m):
        ax.text(-0.75, a, str(a), ha="right", va="center", color=RED)
    for b in range(n):
        ax.text(b, -0.75, str(b), ha="center", va="bottom", color=RED)
    ax.text(-1.45, (m - 1) / 2, "$a$", ha="center", va="center", color=RED, fontsize=14)
    ax.text((n - 1) / 2, -1.45, "$b$", ha="center", va="center", color=RED, fontsize=14)
    ax.text((n - 1) / 2, m - 0.1, rf"$\mathbb{{Z}}/{m}\otimes\mathbb{{Z}}/{n}$", ha="center", va="center", fontsize=13)
    ax.set_xlim(-1.7, n - .4)
    ax.set_ylim(4.2, -1.8)
    bare(ax)
save(fig)
