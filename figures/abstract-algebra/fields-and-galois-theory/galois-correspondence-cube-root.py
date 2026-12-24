import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def lattice(ax, top, mids, side, bot, e):
    """e = labels of the edges (top-mid, top-side, mid-bottom, side-bottom)"""
    xs = [-2.4, -1.0, 0.4]
    T, B, S = (0, 3), (0, 0), (2.3, 1.0)
    for x in xs:
        ax.plot([T[0], x], [T[1], 2], color=BLUE, lw=1.4)
        ax.plot([x, B[0]], [2, B[1]], color=BLUE, lw=1.4)
    ax.plot([T[0], S[0]], [T[1], S[1]], color=RED, lw=2.2)
    ax.plot([S[0], B[0]], [S[1], B[1]], color=RED, lw=2.2)
    box = dict(fc="white", ec="none", pad=2.5)
    for x, s in zip(xs, mids):
        ax.text(x, 2, s, ha="center", va="center", fontsize=12, bbox=box)
    for p, s in ((T, top), (S, side), (B, bot)):
        ax.text(*p, s, ha="center", va="center", fontsize=13, bbox=box)
    for (x, y), s, c in (((-1.5, 2.62), e[0], BLUE), ((1.45, 2.15), e[1], RED),
                         ((-1.5, 0.95), e[2], BLUE), ((1.35, 0.33), e[3], RED)):
        ax.text(x, y, s, ha="center", va="center", color=c, fontsize=12)
    ax.set_xlim(-3.1, 3.0)
    ax.set_ylim(-0.3, 3.3)
    ax.axis("off")


fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.9))
lattice(axs[0], "$1$", [r"$\langle\tau\rangle$", r"$\langle\rho\tau\rangle$", r"$\langle\rho^2\tau\rangle$"],
        r"$\langle\rho\rangle$", "$S_3$", "2332")
lattice(axs[1], r"$\mathbb{Q}(\alpha,\omega)$",
        [r"$\mathbb{Q}(\alpha)$", r"$\mathbb{Q}(\omega^2\alpha)$", r"$\mathbb{Q}(\omega\alpha)$"],
        r"$\mathbb{Q}(\omega)$", r"$\mathbb{Q}$", "2332")
save(fig)
