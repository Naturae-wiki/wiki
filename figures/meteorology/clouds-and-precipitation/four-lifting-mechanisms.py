"""Sketch (not to scale) of the four ways air is lifted to its condensation level.
Used by content/meteorology/clouds-and-precipitation/cloud-formation-mechanisms.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, save


def cloud(ax, x, y, w, h, n=5):
    """Flat base at y, scalloped top."""
    t = np.linspace(0, np.pi, 9)
    xs, ys = [x], [y]
    for i in range(n):
        c = x + w * (i + 0.5) / n
        lift = h * (0.45 + 0.55 * np.sin(np.pi * (i + 0.5) / n))
        xs += list(c - w / (2 * n) * np.cos(t) * 1.1)
        ys += list(y + lift * (0.75 + 0.25 * np.sin(t)))
    xs.append(x + w)
    ys.append(y)
    ax.fill(xs, ys, fc="#dfe5ea", ec=INK, lw=1.2, zorder=3)


fig, axs = plt.subplots(2, 2, figsize=(7.4, 5.4))
for ax, title in zip(axs.flat, ("a  convection", "b  mountain", "c  warm front", "d  convergence")):
    ax.set(xlim=(0, 10), ylim=(-0.6, 6))
    ax.axis("off")
    ax.set_title(title, loc="left", fontsize=11)
    ax.plot([0, 10], [0, 0], color=INK, lw=1.4)
    ax.plot([0, 10], [2.5, 2.5], color=INK, lw=0.9, ls=(0, (2, 3)))
axs[0, 0].text(0, 2.65, "condensation level", fontsize=8.5)

ax = axs[0, 0]
cloud(ax, 3.8, 2.5, 2.8, 2.6)
for x in (4.4, 5.2, 6.0):
    arrow(ax, (x, 0.35), (0, 1.8), RED)
for x in (2.2, 8.2):
    arrow(ax, (x, 2.1), (0, -1.6), BLUE, lw=1.3)
ax.text(5.2, -0.5, "sun-warmed ground", ha="center", fontsize=8.5)

ax = axs[0, 1]
x = np.linspace(2, 9.6, 30)
m = 3.5 * np.exp(-((x - 5.8) / 1.5) ** 2)
cloud(ax, 3.7, 2.5, 3.4, 2.4)
ax.fill(x, m, fc="#cfc6b8", ec=INK, lw=1.2, zorder=4)
arrow(ax, (0.3, 0.6), (2.3, 0), RED)
arrow(ax, (2.9, 0.75), (1.35, 1.5), RED)
arrow(ax, (7.6, 2.3), (1.4, -1.6), BLUE, lw=1.3)

ax = axs[1, 0]
ax.fill([3, 10, 10], [0, 3.6, 0], fc="#d3dde6", ec=INK, lw=1.2)
ax.fill([6.2, 7.86, 10, 10, 9, 8, 7], [2.5, 2.5, 3.6, 5, 4.75, 4.3, 3.5], fc="#dfe5ea", ec=INK, lw=1.2, zorder=3)
ax.plot([3, 10], [0, 3.6], color=INK, lw=1.2, zorder=5)
arrow(ax, (0.3, 0.7), (2.6, 0), RED)
arrow(ax, (3.4, 0.8), (2.6, 1.34), RED)
ax.text(0.3, 1.0, "warm air", fontsize=8.5)
ax.text(7.7, 0.8, "cold air", fontsize=8.5)

ax = axs[1, 1]
cloud(ax, 3.4, 2.5, 3.4, 1.9)
arrow(ax, (0.4, 0.6), (3.0, 0), RED)
arrow(ax, (9.8, 0.6), (-3.0, 0), RED)
for x in (4.5, 5.7):
    arrow(ax, (x, 0.7), (0, 1.5), RED)
ax.text(5.1, -0.5, "inflow from the sides", ha="center", fontsize=8.5)
fig.tight_layout()
save(fig)
