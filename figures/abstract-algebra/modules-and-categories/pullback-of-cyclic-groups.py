import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

label = {(n % 4, n % 6): n for n in range(12)}
fig, ax = plt.subplots(figsize=(5.4, 3.9))
for a in range(4):
    for b in range(6):
        inside = (a - b) % 2 == 0
        assert inside == ((a, b) in label)
        ax.add_patch(plt.Rectangle((b - .45, a - .45), .9, .9, lw=1, edgecolor=INK if inside else "#b9b2a8",
                                   facecolor=BLUE if inside else "none"))
        if inside:
            ax.text(b, a, str(label[a, b]), color="white", ha="center", va="center", fontsize=13)
bare(ax)
for b in range(6):
    ax.text(b, -.75, str(b), ha="center", va="center")
for a in range(4):
    ax.text(-.75, a, str(a), ha="center", va="center")
ax.text(2.5, -1.25, r"$b$ in $\mathbb{Z}/6$", ha="center", va="center", color=RED)
ax.text(-1.25, 1.5, r"$a$ in $\mathbb{Z}/4$", ha="center", va="center", rotation=90, color=RED)
ax.set_xlim(-1.6, 5.6)
ax.set_ylim(-1.6, 3.6)
save(fig)
