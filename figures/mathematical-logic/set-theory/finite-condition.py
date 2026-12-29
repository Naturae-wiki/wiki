import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

rows = [r"$\alpha$", r"$\beta$", r"$\gamma$"]
q = {(0, 0): 1, (0, 1): 0, (0, 3): 1, (1, 0): 1, (1, 3): 1, (1, 4): 0, (2, 1): 1, (2, 2): 0, (2, 4): 1}
both = [n for n in range(7) if (0, n) in q and (1, n) in q]
assert len(q) == 9 and both == [0, 3] and all(q[0, n] == q[1, n] for n in both)
new = next(n for n in range(7) if all((r, n) not in q for r in range(3)))
assert new == 5
fig, ax = plt.subplots(figsize=(6, 2.9))
for r in range(3):
    ax.text(-.45, -r, rows[r], ha="center", va="center", fontsize=14)
    ax.text(7.35, -r, r"$\cdots$", ha="center", va="center", fontsize=13)
    for n in range(7):
        ax.add_patch(plt.Rectangle((n + .03, -r - .47), .94, .94, fill=False, edgecolor=INK, lw=.6, alpha=.5))
        if (r, n) in q:
            ax.text(n + .5, -r, f"${q[r, n]}$", ha="center", va="center", fontsize=14, color=BLUE)
for r, val in ((0, 0), (1, 1)):
    ax.add_patch(plt.Rectangle((new + .03, -r - .47), .94, .94, facecolor=RED, alpha=.2))
    ax.text(new + .5, -r, f"${val}$", ha="center", va="center", fontsize=14, color=RED)
for n in range(7):
    ax.text(n + .5, .75, f"${n}$", ha="center", va="center", fontsize=11)
ax.text(-.45, .75, "$n$", ha="center", va="center", fontsize=11)
ax.add_patch(plt.Rectangle((0, -1.5), 7, 2, fill=False, edgecolor=INK, lw=2))
ax.set_xlim(-.8, 7.7); ax.set_ylim(-2.6, 1.05)
bare(ax)
save(fig)
