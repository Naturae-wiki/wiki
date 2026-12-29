import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 2, figsize=(7.6, 4.0))
for ax, d in zip(axs, (3, 5)):
    r = np.sqrt(d)
    ax.axhline(0, color=INK, lw=0.7)
    ax.axvline(0, color=INK, lw=0.7)
    full = [(a, b * r) for a in range(-3, 4) for b in range(-2, 3) if abs(b * r) < 4.6]
    ax.plot(*zip(*full), "o", color=BLUE, ms=7, ls="none")
    if d == 3:
        half = [(a + .5, (b + .5) * r) for a in range(-3, 3) for b in range(-3, 3) if abs((b + .5) * r) < 4.6]
        ax.plot(*zip(*half), "o", mfc="white", mec=RED, mew=1.6, ms=7, ls="none")
        w = (0.5, r / 2)
        lab = r"$\omega$"
    else:
        w = (0, r)
        lab = r"$\sqrt{-5}$"
    cell = np.array([(0, 0), (1, 0), (1 + w[0], w[1]), w])
    ax.fill(*cell.T, color=OCHRE, alpha=0.3, lw=0)
    ax.text(0.75, w[1] + (0.6 if d == 5 else 0.42), lab, ha="center", va="center", fontsize=13)
    ax.text(1.3, -0.45, "1", ha="center", va="center")
    ax.set_xlim(-3.4, 3.4)
    ax.set_ylim(-4.9, 4.9)
    ax.text(0, -5.5, rf"$\mathbb{{Q}}(\sqrt{{-{d}}})$", ha="center", fontsize=13)
    bare(ax)
save(fig)
