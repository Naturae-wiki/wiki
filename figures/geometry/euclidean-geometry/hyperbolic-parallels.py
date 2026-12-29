import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7, 3.8))
P = (1.0, 1.0)
top = 3.0
ax.axhline(0, color=INK, lw=1.2)
ax.plot([0, 0], [0, top], color=INK, lw=2.6)
ax.plot([1, 1], [0, top], color=BLUE, lw=1.6)
for m, color in ((1.25, BLUE), (1.8, BLUE), (3.0, BLUE), (0.1, RED)):
    r = np.hypot(m - P[0], P[1])  # half-circle with centre m on the axis, through P
    t = np.linspace(0, np.pi, 90)
    ax.plot(m + r * np.cos(t), r * np.sin(t), color=color, lw=1.6)
    if color == BLUE:
        assert m - r > 0
ax.plot(*P, "o", color=INK, zorder=5)
ax.annotate("$P$", P, (-10, 21), textcoords="offset points", ha="center", va="center", fontsize=13)
ax.text(-0.12, 2.75, "given line", ha="right")
ax.text(5.35, -0.3, "border, at infinite distance", ha="right", fontsize=10)
ax.set_xlim(-1.6, 5.5)
ax.set_ylim(-0.4, top + 0.05)
bare(ax)
save(fig)
