"""Sketch section for ordering ten events by geometry alone."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from matplotlib.patches import Polygon

m = np.tan(np.radians(25))                      # dip of the older beds
fx, fd, slip = 9.0, np.radians(65), 1.7          # fault: outcrop, dip, normal slip
dx, dy = slip * np.cos(fd), -slip * np.sin(fd)
bot = -5.0
xf = lambda y: fx - y / np.tan(fd)               # fault trace
fig, ax = plt.subplots(figsize=(8.8, 4.6))
cols = ["#cdc6bb", "#efe0b5", "#dfe6ea"]
s12, s23 = 4.6 * m, 7.8 * m                      # contacts at the old surface, left block
left = Polygon([(0, 0), (fx, 0), (xf(bot), bot), (0, bot)], transform=ax.transData)
right = Polygon([(fx, 0), (16, 0), (16, bot), (xf(bot), bot)], transform=ax.transData)
x = np.array([-1.0, 18.0])
for clip, ox, oy in ((left, 0, 0), (right, dx, dy)):
    c12, c23 = s12 - m * (x - ox) + oy, s23 - m * (x - ox) + oy
    for lo, hi, c in ((np.full(2, -30.0), c12, cols[0]), (c12, c23, cols[1]), (c23, np.full(2, 30.0), cols[2])):
        p = ax.fill(np.r_[x, x[::-1]], np.r_[lo, hi[::-1]], fc=c, ec="none")[0]
        p.set_clip_path(clip)
    for c in (c12, c23):
        ax.plot(x, c, color=INK, lw=1.1)[0].set_clip_path(clip)
# granite
g = np.array([(12.0, 0), (11.7, -1.2), (12.2, -2.4), (11.6, -3.6), (11.9, bot), (15.2, bot), (14.9, -3.2), (15.3, -1.8), (14.8, 0)])
ax.fill(*g.T, fc="#e9b9ab", ec=INK, lw=1.2, zorder=3)
rng = np.random.default_rng(3)
for px, py in zip(12.5 + 2 * rng.random(12), -0.4 - 4.2 * rng.random(12)):
    ax.plot(px, py, marker="+", color=INK, ms=6, zorder=4)
ax.plot([xf(0), xf(bot)], [0, bot], color=RED, lw=2.4)
for y0, y1, c in ((0, 1.1, "#e6d3a0"), (1.1, 2.2, "#d7dccf")):
    ax.fill([0, 16, 16, 0], [y0, y0, y1, y1], fc=c, ec=INK, lw=1.1)
for px in (11.4, 12.3, 13.1, 14.0, 14.9, 15.5):
    ax.plot(px, 0.17, "o", ms=6, mfc="#e9b9ab", mec=INK)
xx = np.linspace(0, 16, 60)
ax.plot(xx, 0.06 * np.sin(5 * xx), color=INK, lw=2.6, zorder=3.5)
ax.fill([2.3, 2.75, 2.75, 2.3], [bot, bot, 2.2, 2.2], fc="#4a4540", ec=INK, zorder=4)
bb = dict(fc="white", ec="none", pad=1, alpha=0.85)
for px, py, s in ((4.6, -2.6, "1"), (7.6, -1.0, "2"), (10.6, -1.6, "3"), (13.5, -2.6, "G"), (6.5, .55, "4"), (6.5, 1.65, "5"), (3.25, -3.9, "K"), (10.0, -3.9, "F")):
    ax.text(px, py, s, fontsize=13, weight="bold", ha="center", va="center", bbox=bb, zorder=5)
ax.text(16.2, 0, "U", fontsize=13, weight="bold", va="center")
ax.set_xlim(-0.2, 16.9); ax.set_ylim(bot, 2.5)
bare(ax)
fig.tight_layout()
save(fig)
