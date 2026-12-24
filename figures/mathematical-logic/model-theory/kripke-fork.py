import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6, 3.2))
pos = {"w": (0, 0), "v": (-1.5, 1.6), "u": (1.5, 1.6)}
above = {"w": "wvu", "v": "v", "u": "u"}
V = {"v"}
for s, q in pos.items():
    yes = s in V
    neg = not any(x in V for x in above[s])
    col = GREEN if yes else RED if neg else BLUE
    label = "forces $p$" if yes else r"forces $\neg p$" if neg else r"forces neither $p$ nor $\neg p$"
    ax.scatter(*q, s=620, color=col, zorder=3)
    ax.text(*q, f"${s}$", color="white", ha="center", va="center", fontsize=14, zorder=4)
    ax.text(q[0], q[1] + (.42 if s != "w" else -.55), label, ha="center", fontsize=12, color=col)
for s in "vu":
    d = np.array(pos[s]) / np.hypot(*pos[s])
    arrow(ax, d * .3, np.array(pos[s]) - .6 * d)
ax.set_xlim(-2.6, 2.6); ax.set_ylim(-.8, 2.3)
bare(ax)
save(fig)
