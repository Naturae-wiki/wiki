import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

r = np.sqrt(5)
fig, axs = plt.subplots(1, 2, figsize=(7.6, 4.4))
P = [(a, b) for a in range(-4, 5) for b in range(-2, 3)]
for i, ax in enumerate(axs):
    ax.axhline(0, color=INK, lw=0.6)
    ax.axvline(0, color=INK, lw=0.6)
    inn = [(a, b * r) for a, b in P if i == 0 or (a - b) % 2 == 0]
    out = [(a, b * r) for a, b in P if i == 1 and (a - b) % 2]
    u, v = ((1, 0), (0, r)) if i == 0 else ((2, 0), (1, r))
    c = np.array([(0, 0), u, (u[0] + v[0], u[1] + v[1]), v])
    ax.fill(*c.T, color=OCHRE, alpha=0.35, lw=0)
    if out:
        ax.plot(*zip(*out), "o", mfc="white", mec=INK, mew=0.8, ms=4, ls="none")
    ax.plot(*zip(*inn), "o", color=RED if i else BLUE, ms=7, ls="none")
    ax.text(u[0] + 0.1, -0.5, str(u[0]), ha="center", va="center")
    ax.text(1.35 if i else 0.8, v[1] + 0.6, r"$1+\sqrt{-5}$" if i else r"$\sqrt{-5}$", ha="center", va="center")
    ax.text(0, -5.6, r"$\mathfrak{p}=(2,\,1+\sqrt{-5})$" if i else r"$\mathbb{Z}[\sqrt{-5}]$", ha="center", fontsize=13)
    bare(ax)
save(fig)
