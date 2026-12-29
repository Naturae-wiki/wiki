import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Section of a Gilbert delta and plan views of three delta types (sketches, not to scale).
from matplotlib.patches import Polygon
SEA, SAND, LAND = "#dbe6ec", "#ecdfc4", "#d8d0c2"
fig = plt.figure(figsize=(10, 6.4))
gs = fig.add_gridspec(2, 3, height_ratios=[1, 1.25])
ax = fig.add_subplot(gs[0, :])
ax.fill([0, 20, 20, 0], [0, 0, 3, 3], color=SEA, lw=0)
ax.fill([0, 20, 20, 0], [-0.9, -0.9, 0, 0], color=LAND, lw=0)
xf = 11.0                                # brink of the delta
ax.fill([0, 0, xf, xf + 4.2, 19.5, 0], [0, 3.45, 3.0, 0.45, 0, 0], color=SAND, lw=0)
for x in np.arange(1.6, xf + 0.1, 1.35):
    ax.plot([x, x + 4.2], [3.0 - 0.0, 0.45], color=INK, lw=0.9)
    ax.plot([x + 4.2, x + 6.2], [0.45, 0.0 + 0.12], color=INK, lw=0.6)
ax.plot([0, xf], [3.45, 3.0], color=INK, lw=1.6)
ax.plot([0, xf], [3.22, 3.0], color=INK, lw=0.7)
ax.plot([0, xf], [3.0, 3.0], color=INK, lw=0.7)
ax.plot([xf, 20], [3, 3], color=BLUE, lw=1.4)
ax.plot([0, 20], [0, 0], color=INK, lw=1)
arrow(ax, (1.0, 3.85), (3, 0), color=BLUE)
ax.text(4.3, 3.85, "river", va="center", color=BLUE)
box = dict(facecolor="white", edgecolor="none", pad=1.5, alpha=0.9)
ax.annotate("topset", (8.2, 3.1), (8.2, 3.95), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=1))
ax.text(7.2, 1.7, "foresets", ha="center", va="center", bbox=box)
ax.annotate("bottomset", (17.2, 0.2), (17.6, 1.1), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=1))
ax.text(17.6, 2.2, "lake", ha="center", color=BLUE)
arrow(ax, (13.2, 1.95), (2.2, 0), color=RED)
ax.text(14.3, 2.15, "advance", color=RED, ha="center")
ax.set_xlim(0, 20)
ax.set_ylim(-0.9, 4.4)
ax.axis("off")


def panel(i, title, body):
    a = fig.add_subplot(gs[1, i])
    a.add_patch(Polygon([(0, 0), (10, 0), (10, 8), (0, 8)], closed=True, facecolor=SEA, edgecolor="none"))
    a.add_patch(Polygon(body, closed=True, facecolor=SAND, edgecolor=INK, lw=1.2))
    a.set_xlim(0, 10)
    a.set_ylim(-1.1, 8)
    bare(a)
    a.text(5, -0.6, title, ha="center", va="center")
    return a


a = panel(0, "river-dominated", [(0, 8), (0, 6), (3.2, 5.8), (4.1, 4.6), (2.9, 3.6), (1.5, 3.1), (1.7, 2.7), (3.2, 3.0), (4.4, 3.6),
          (4.4, 2.2), (3.9, 0.8), (4.4, 0.6), (5.0, 2.0), (5.3, 3.3), (6.4, 2.2), (7.7, 1.4), (7.9, 1.8), (6.9, 2.9), (5.9, 4.3), (6.6, 5.7), (10, 6), (10, 8)])
for xy in ([(5, 8), (5.0, 4.2), (4.8, 2.4), (4.2, 0.7)], [(5.0, 4.2), (3.4, 3.35), (1.6, 2.9)], [(5.0, 4.2), (6.4, 2.6), (7.8, 1.6)]):
    a.plot(*zip(*xy), color=BLUE, lw=2)
t = np.linspace(0, 10, 30)
a = panel(1, "wave-dominated", [(0, 8)] + [(x, 5.6 - 2.6 * np.exp(-((x - 5) / 2.0) ** 2)) for x in t] + [(10, 8)])
a.plot([5, 5], [8, 3.0], color=BLUE, lw=2)
for k in (0.45, 0.9):
    a.plot(t[3:-3], 5.6 - 2.6 * np.exp(-((t[3:-3] - 5) / 2.0) ** 2) + k, color=INK, lw=0.7)
for y in (0.6, 1.2, 1.8):
    a.plot([2.5, 7.5], [y, y], color=BLUE, lw=1)
arrow(a, (4.2, 2.75), (-2.0, 1.3), color=RED, lw=1.6)
arrow(a, (5.8, 2.75), (2.0, 1.3), color=RED, lw=1.6)
a = panel(2, "tide-dominated", [(0, 8), (0, 4.6), (1.4, 4.2), (2.0, 5.6), (2.5, 4.0), (3.7, 3.7), (4.2, 5.4), (4.7, 3.6), (5.6, 3.6),
          (6.0, 5.3), (6.6, 3.8), (7.6, 4.0), (8.1, 5.6), (8.7, 4.2), (10, 4.6), (10, 8)])
for x, y, L in ((2.0, 1.6, 1.9), (3.2, 0.9, 2.0), (4.3, 1.5, 1.5), (5.4, 0.8, 2.1), (6.5, 1.4, 1.8), (7.9, 1.7, 1.8)):
    a.add_patch(Polygon([(x - 0.22, y), (x, y + L), (x + 0.22, y), (x, y - 0.3)], closed=True, facecolor=SAND, edgecolor=INK, lw=0.9))
for x1 in (2.0, 4.2, 6.0, 8.1):
    a.plot([5, x1, x1], [7.4, 6.4, 5.5], color=BLUE, lw=1.6)
a.plot([5, 5], [8, 7.4], color=BLUE, lw=2)
a.annotate("", (9.4, 3.8), (9.4, 1.0), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1.8))
fig.tight_layout()
save(fig)
