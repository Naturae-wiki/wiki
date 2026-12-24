import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

COL = {"a": RED, "b": BLUE, "c": GREEN, "d": OCHRE}


def polygon(ax, word, name):
    """Capital letter = side traversed against its arrow."""
    n = len(word)
    ang = -np.pi / 2 + np.pi / n + 2 * np.pi * np.arange(n + 1) / n
    P = np.c_[np.cos(ang), np.sin(ang)]
    ax.fill(P[:, 0], P[:, 1], color=INK, alpha=0.05, lw=0)
    for i, ch in enumerate(word):
        p, q = P[i], P[i + 1]
        c = COL[ch.lower()]
        ax.plot(*zip(p, q), color=c, lw=2.2)
        u, v = (p, q) if ch.islower() else (q, p)
        arrow(ax, u + 0.4 * (v - u), 0.24 * (v - u), color=c)
        m = (p + q) / 2
        m = m * (1 + 0.2 / np.hypot(*m))
        ax.text(*m, f"${ch.lower()}$", color=c, ha="center", va="center")
    ax.text(0, 0, name, ha="center", va="center", fontsize=9)
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    bare(ax)


fig, axes = plt.subplots(1, 4, figsize=(8.4, 2.4))
polygon(axes[0], "abAB", "torus")
polygon(axes[1], "abaB", "Klein\nbottle")
polygon(axes[2], "abab", "projective\nplane")
polygon(axes[3], "abABcdCD", "sum of\ntwo tori")
fig.tight_layout()
save(fig)
