import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

t = np.linspace(0, 2 * np.pi, 150)
fig, ax = plt.subplots(figsize=(5.2, 5.0))
ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.3)
ax.plot([-1.25, 1.35], [0, 0], color=INK, lw=0.8)
ax.plot([0, 0], [-1.15, 1.2], color=INK, lw=0.8)
y = (np.sqrt(5) - 1) / 2                       # OP = 2 cos 72 degrees
r = np.sqrt(5) / 2                             # distance from M to (0, 1)
s = np.linspace(-0.12, np.arctan2(1, 0.5) + 0.12, 60)
ax.plot(-0.5 + r * np.cos(s), r * np.sin(s), color=BLUE, lw=1.6)
ax.plot([-0.5, 0], [0, 1], color=BLUE, lw=1.1, ls="--")
ax.plot([y / 2] * 2, [-1.12, 1.12], color=GREEN, lw=1.5, ls="--")
k = 2 * np.pi * np.arange(6) / 5
ax.plot(np.cos(k), np.sin(k), color=RED, lw=2.2, marker="o", ms=5)
for p in ((-0.5, 0), (0, 0), (y, 0), (0, 1)):
    ax.plot(*p, "o", color=INK, ms=4.5, zorder=5)
ax.text(-0.5, -0.13, "$M$", ha="center", fontsize=13)
ax.text(-0.09, -0.13, "$O$", ha="center", fontsize=13)
ax.text(y + 0.12, -0.13, "$P$", ha="center", fontsize=13)
ax.text(-0.05, 1.07, "$(0,1)$", ha="right", fontsize=12)
ax.text(1.05, 0.06, "$(1,0)$", fontsize=12)
bare(ax)
save(fig)
