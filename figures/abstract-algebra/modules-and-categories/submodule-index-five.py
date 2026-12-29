import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# classes of Z^2 modulo N = <(2,1), (1,3)>: x - 2y mod 5
fig, ax = plt.subplots(figsize=(5.4, 4.6))
ax.fill([0, 2, 3, 1], [0, 1, 4, 3], color=OCHRE, alpha=0.18, lw=0)
for x in range(-2, 6):
    for y in range(-1, 6):
        c = (x - 2 * y) % 5
        if c == 0:
            ax.plot(x, y, "o", color=BLUE, ms=17)
        ax.text(x, y, str(c), ha="center", va="center", fontsize=11, color="white" if c == 0 else INK)
for v, name, off in (((2, 1), "$u$", (0.52, -0.05)), ((1, 3), "$v$", (-0.35, 0))):
    n = np.hypot(*v)
    s = 0.24 / n
    arrow(ax, (v[0] * s, v[1] * s), (v[0] * (1 - 2 * s), v[1] * (1 - 2 * s)), color=RED)
    ax.text(v[0] / 2 + off[0], v[1] / 2 + off[1], name, color=RED, fontsize=15, ha="center", va="center")
ax.set_xlim(-2.5, 5.5)
ax.set_ylim(-1.5, 5.5)
bare(ax)
save(fig)
