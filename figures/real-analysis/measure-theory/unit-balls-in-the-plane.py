import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.8, 4.8))
t = np.linspace(0, 2 * np.pi, 161)
c, s = np.cos(t), np.sin(t)
for p, col, ls in ((0.5, OCHRE, "--"), (1, GREEN, "-"), (2, BLUE, "-"), (4, RED, "-")):
    x = np.sign(c) * np.abs(c) ** (2 / p)
    y = np.sign(s) * np.abs(s) ** (2 / p)
    ax.plot(x, y, color=col, ls=ls)
    d = 2 ** (-1 / p)
    if p == 4:
        ax.text(d + 0.04, d + 0.04, "$p=4$", color=col, ha="left", va="bottom")
    else:
        ax.text(d - 0.03, d - 0.03, "$p=1/2$" if p == 0.5 else f"$p={p}$", color=col, ha="right", va="top")
ax.set_aspect("equal")
ax.set_xlim(-1.15, 1.25)
ax.set_ylim(-1.15, 1.25)
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
fig.tight_layout()
save(fig)
