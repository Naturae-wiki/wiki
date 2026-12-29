import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: cliff retreat and shore platform. Right: drift, spit and barrier in plan. Sketches, not to scale.
from matplotlib.patches import Polygon
SEA, LAND, SAND = "#dbe6ec", "#d8d0c2", "#f0dfb4"
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.6))

ax.fill([0, 6.1, 6.1, 0], [-1.6, -1.6, 0.3, 0.3], color=SEA, lw=0)
ax.fill([6.05, 6.5, 6.05], [0.1, 0.3, 0.3], color=SEA, lw=0)
land = [(0, -1.6), (0, -1.1), (1.6, -0.75), (6.0, 0.1), (6.45, 0.35), (6.1, 0.75), (6.1, 3.6), (10, 3.9), (10, -1.6)]
ax.add_patch(Polygon(land, closed=True, facecolor=LAND, edgecolor=INK, lw=1.4))
for x, top in ((2.2, 3.3), (4.1, 3.45)):
    ax.plot([x, x], [-0.65 + (x - 2.2) * 0.2, top], color=INK, lw=1.1, ls="--")
ax.plot([2.2, 6.1], [3.3, 3.6], color=INK, lw=1.1, ls="--")
ax.plot([0, 6.2], [0.3, 0.3], color=BLUE, lw=1.3)
ax.plot([0, 3.35], [-0.42, -0.42], color=BLUE, lw=1.3, ls=":")
ax.text(0.1, 0.42, "high tide", color=BLUE)
ax.text(0.1, -0.36, "low tide", color=BLUE, va="bottom")
arrow(ax, (2.4, 2.4), (3.4, 0), color=RED, lw=1.8)
ax.text(4.1, 2.55, "cliff retreats", color=RED, ha="center",
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.annotate("notch", (6.35, 0.4), (7.3, 1.3), arrowprops=dict(arrowstyle="-", color=INK, lw=1))
ax.annotate("shore platform", (4.3, -0.25), (4.4, -1.25), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=1))
ax.text(8.2, 2.6, "cliff", ha="center")
ax.set_xlim(0, 10)
ax.set_ylim(-1.7, 4.3)
bare(ax)

bx.add_patch(Polygon([(0, 0), (10, 0), (10, 7.2), (0, 7.2)], closed=True, facecolor=SEA, edgecolor="none"))
coast = [(0, 7.2), (0, 4.6), (3.6, 4.6), (3.9, 5.7), (5, 6.3), (7.2, 6.3), (8.4, 5.7), (8.8, 4.6), (10, 4.6), (10, 7.2)]
bx.add_patch(Polygon(coast, closed=True, facecolor=LAND, edgecolor=INK, lw=1.4))
spit = [(0, 4.6), (3.6, 4.6), (6.2, 4.55), (6.9, 4.85), (7.0, 5.25), (7.35, 5.05), (7.2, 4.5), (6.4, 4.15), (0, 4.15)]
bx.add_patch(Polygon(spit, closed=True, facecolor=SAND, edgecolor=INK, lw=1))
bx.text(1.8, 5.8, "land", ha="center")
bx.text(5.5, 5.35, "sheltered\nwater", ha="center", va="center")
bx.annotate("spit", (6.6, 4.35), (8.0, 3.5), arrowprops=dict(arrowstyle="-", color=INK, lw=1))
# swash and backwash zigzag
xz = [0.4]
yz = [3.95]
for i in range(5):
    xz += [xz[-1] + 0.65, xz[-1] + 0.65]
    yz += [4.45, 3.95]
bx.plot(xz, yz, color=RED, lw=1.5)
arrow(bx, (0.4, 3.55), (4.4, 0), color=RED, lw=2)
bx.text(2.6, 3.1, "longshore drift", color=RED, ha="center")
for k in range(3):       # wave crests, slanting to the shore, bending towards parallel
    x = np.linspace(0.3, 9.6, 2)
    bx.plot(x, 2.4 - 0.75 * k - 0.05 * (k + 0.6) * (x - 0.3), color=BLUE, lw=1)
arrow(bx, (8.0, 0.25), (0.2, 1.7), color=BLUE, lw=2)
bx.set_xlim(0, 10)
bx.set_ylim(-0.1, 7.3)
bx.text(9.0, 1.45, "waves", color=BLUE, ha="center")
bare(bx)
fig.tight_layout(w_pad=1.5)
save(fig)
