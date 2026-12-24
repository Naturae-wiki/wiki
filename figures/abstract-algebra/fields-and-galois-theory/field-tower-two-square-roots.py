import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# lattice of Q(sqrt2, sqrt3); every edge has degree 2
P = {r"$\mathbb{Q}(\sqrt{2},\sqrt{3})$": (0, 2), r"$\mathbb{Q}(\sqrt{2})$": (-2, 1),
     r"$\mathbb{Q}(\sqrt{6})$": (0, 1), r"$\mathbb{Q}(\sqrt{3})$": (2, 1), r"$\mathbb{Q}$": (0, 0)}
top, a, b, c, bot = P.values()
fig, ax = plt.subplots(figsize=(5.6, 3.6))
for m, col in ((a, RED), (b, BLUE), (c, GREEN)):
    for q in (top, bot):
        ax.plot([m[0], q[0]], [m[1], q[1]], color=col, lw=1.6, zorder=1)
        ax.text((m[0] + q[0]) / 2, (m[1] + q[1]) / 2, "2", ha="center", va="center", fontsize=11,
                color=col, bbox=dict(fc="white", ec="none", pad=2))
for s, (x, y) in P.items():
    ax.text(x, y, s, ha="center", va="center", fontsize=14, zorder=3, bbox=dict(fc="white", ec="none", pad=4))
ax.set_xlim(-2.8, 2.8)
ax.set_ylim(-0.25, 2.25)
ax.axis("off")
save(fig)
