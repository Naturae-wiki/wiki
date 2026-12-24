import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7, 2.6))


def edge(x, y, color, label, where):
    ax.plot(x, y, color=color, lw=2)
    i = len(x) // 2
    arrow(ax, (x[i - 1], y[i - 1]), (x[i + 1] - x[i - 1], y[i + 1] - y[i - 1]), color=color)
    ax.text(*where, label, color=color, ha="center", va="center")


s = np.linspace(0, 1, 61)
for x0, color, name in ((0, RED, "$a$"), (2, BLUE, "$b$")):
    edge(x0 + 2 * s, 0.6 * np.sin(np.pi * s), color, name, (x0 + 1, 0.88))
    edge(x0 + 2 - 2 * s, -0.6 * np.sin(np.pi * s), color, name, (x0 + 1, -0.88))
t = 2 * np.pi * s
edge(-0.6 + 0.6 * np.cos(t), 0.6 * np.sin(t), BLUE, "$b$", (-1.42, 0))
edge(4.6 - 0.6 * np.cos(t), 0.6 * np.sin(t), RED, "$a$", (5.42, 0))
for k, dx in ((0, 0.24), (2, 0), (4, -0.24)):
    ax.plot([k], [0], "o", color=INK, ms=6)
    ax.text(k + dx, 0 if dx else 0.32, str(k // 2 + 1), ha="center", va="center")
ax.set_xlim(-1.7, 5.7)
ax.set_ylim(-1.1, 1.1)
bare(ax)
save(fig)
