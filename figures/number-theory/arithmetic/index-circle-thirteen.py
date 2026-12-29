import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

p, g = 13, 2
powers = [pow(g, i, p) for i in range(p - 1)]


def place(a):
    t = np.pi / 2 - 2 * np.pi * powers.index(a) / (p - 1)
    return np.array([np.cos(t), np.sin(t)])


fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.4))
colours = [RED, BLUE, GREEN, OCHRE]
for ax, m in zip(axes, (2, 3)):
    for a in powers:
        u, v = place(a), place(a * m % p)
        w = (v - u) / np.linalg.norm(v - u)
        c = BLUE if m == 2 else colours[powers.index(a) % 4]
        arrow(ax, u + 0.13 * w, v - u - 0.26 * w, color=c, lw=1.3)
    for a in powers:
        x, y = place(a)
        ax.plot(x, y, "o", ms=17, mfc="white", mec=INK, mew=1, zorder=3)
        ax.text(x, y, str(a), ha="center", va="center_baseline", fontsize=10, zorder=4)
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.45, 1.2)
    ax.text(0, -1.38, rf"$x \mapsto {m}x$", ha="center")
    bare(ax)
save(fig)
