"""Top: plan views of four channel patterns. Bottom: cross-section of a bend and of a terraced valley (sketches).
The meander is a sine-generated curve with wavelength 11 widths and apex radius 2.34 widths."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

WATER, SAND, PLAIN = "#a9c4d6", "#e3cf9f", "#d8d2c4"
fig = plt.figure(figsize=(9.2, 5.9))
gs = fig.add_gridspec(2, 1, height_ratios=[1.55, 1], left=0.01, right=0.99, top=0.95, bottom=0.02, hspace=0.12)
top = gs[0].subgridspec(1, 4, wspace=0.08)
bot = gs[1].subgridspec(1, 2, wspace=0.08)


def plan(i, title):
    ax = fig.add_subplot(top[i])
    ax.set_title(title, fontsize=11)
    ax.set_xlim(-6, 6)
    ax.set_ylim(0, 16)
    bare(ax)
    return ax


def ribbon(ax, x, y, w, **kw):
    tx, ty = np.gradient(x), np.gradient(y)
    n = np.hypot(tx, ty)
    nx, ny = -ty / n * w / 2, tx / n * w / 2
    ax.fill(np.r_[x + nx, (x - nx)[::-1]], np.r_[y + ny, (y - ny)[::-1]], facecolor=WATER, edgecolor=INK, lw=.8, **kw)


y = np.linspace(0, 16, 25)
ax = plan(0, "straight")
ribbon(ax, 0 * y, y, 1.3)
ax.plot(.38 * np.sin(2 * np.pi * y / 8), y, color=INK, lw=1, ls="--")
arrow(ax, (2.6, 11), (0, -4), INK, 1.4)
ax.text(3.1, 8.6, "flow", fontsize=10)

# width 1; J0(1.55) = 0.484, so the wavelength 11 needs an arc length 22.7
om, M = 1.55, 11 / 0.4838
s = np.linspace(-M * .22, M * 1.22, 61)
th = om * np.cos(2 * np.pi * s / M)
ds = s[1] - s[0]
yy = np.cumsum(np.cos(th)) * ds
xx = np.cumsum(np.sin(th)) * ds
xx -= (xx.max() + xx.min()) / 2
yy += 8 - (yy.max() + yy.min()) / 2
ax = plan(1, "meandering")
ribbon(ax, xx, yy, 1.0)

rng = np.random.default_rng(4)
ax = plan(2, "braided")
edge = 2.7 + .25 * np.sin(y)
ax.fill(np.r_[-edge, edge[::-1]], np.r_[y, y[::-1]], facecolor=WATER, edgecolor=INK, lw=.8)
for r, row in enumerate([(-1.3, .9), (.1,), (-1.5, 1.3), (-.3, 1.7), (-1.6, .7), (.4,), (-1.2, 1.4)]):
    for cx in row:
        L, w = rng.uniform(1.4, 3.0), rng.uniform(.6, 1.25)
        cy = 1.5 + 2.15 * r + rng.uniform(-.4, .4)
        cx = cx + rng.uniform(-.25, .25)
        lo, hi = max(cy - L / 2, .1), min(cy + L / 2, 15.9)
        u = np.linspace(-1, 1, 6)
        yb, half = (lo + hi) / 2 + (hi - lo) / 2 * u, w / 2 * (1 - u ** 2)
        ax.fill(np.r_[cx + half, (cx - .7 * half)[::-1]], np.r_[yb, yb[::-1]], facecolor=SAND, edgecolor=INK, lw=.6)

ax = plan(3, "anastomosing")
b = np.linspace(0, 16, 24)
bump = np.sin(np.pi * b / 16)
paths = [4.4 * bump ** .8 + .5 * bump * np.sin(1.1 * b), -4.2 * bump ** .8 + .5 * bump * np.sin(1.0 * b + 2),
         -.5 * bump + .5 * bump * np.sin(1.2 * b + 1)]
for w, c in ((.95, INK), (.7, WATER)):  # outline first, then water, so the junctions stay open
    for x in paths:
        tx, ty = np.gradient(x), np.gradient(b)
        n = np.hypot(tx, ty)
        ax.fill(np.r_[x - ty / n * w / 2, (x + ty / n * w / 2)[::-1]], np.r_[b + tx / n * w / 2, (b - tx / n * w / 2)[::-1]], color=c, lw=0)
ax.text(1.85, 8, "flood-\nplain", fontsize=9, ha="center", va="center")

ax = fig.add_subplot(bot[0])
ax.set_xlim(0, 20)
ax.set_ylim(-1.2, 7)
bx = np.array([0, 2, 5, 9, 12.5, 14.6, 15.6, 16.0, 20])
by = np.array([5.2, 5.0, 4.0, 2.6, 1.3, .7, 1.4, 5.2, 5.2])
ax.fill(np.r_[bx, 20, 0], np.r_[by, -1, -1], color=PLAIN, lw=0)
ax.fill([2, 5, 9, 12.5, 11.0, 7, 3, 0, 0], [5.0, 4.0, 2.6, 1.3, .6, 1.9, 3.3, 4.2, 5.2], color=SAND, lw=0)
ax.fill([4.0, 5, 9, 12.5, 14.6, 15.6, 15.95], [4.33, 4.0, 2.6, 1.3, .7, 1.4, 4.6], color=WATER, lw=0)
ax.plot(bx, by, color=INK, lw=1.2)
ax.plot([4.0, 15.95], [4.33, 4.6], color=BLUE, lw=1.5)
arrow(ax, (9.2, 4.0), (4.6, .1), BLUE, 1.6)
arrow(ax, (14.9, 3.7), (-.2, -2.0), BLUE, 1.6)
arrow(ax, (13.2, 1.7), (-4.4, 1.55), BLUE, 1.6)
ax.text(16.3, 5.6, "cut bank", fontsize=10)
ax.text(1.2, 5.6, "point bar", fontsize=10)
ax.text(10, -.6, "river bend", fontsize=10, ha="center")
arrow(ax, (16.5, 3.2), (2.2, 0), RED, 1.6)
bare(ax)

ax = fig.add_subplot(bot[1])
ax.set_xlim(0, 20)
ax.set_ylim(-1.2, 7)
tx = [0, 1.2, 1.6, 4.6, 5.0, 7.6, 8.0, 9.2, 9.4, 10.8, 11.0, 13.4, 13.8, 17.2, 17.6, 20]
ty = [6.6, 6.2, 4.6, 4.6, 3.2, 3.2, 1.8, 1.8, 1.1, 1.1, 1.8, 1.8, 4.6, 4.6, 6.2, 6.6]
ax.fill(np.r_[tx, 20, 0], np.r_[ty, -1, -1], color=PLAIN, lw=0)
ax.plot(tx, ty, color=INK, lw=1.2)
ax.fill([9.25, 9.4, 10.8, 10.95], [1.6, 1.1, 1.1, 1.6], color=WATER, lw=0)
ax.text(3.1, 4.9, "T1", fontsize=10, ha="center")
ax.text(6.3, 3.5, "T2", fontsize=10, ha="center")
ax.text(15.5, 4.9, "T1", fontsize=10, ha="center")
ax.text(12.2, 2.1, "plain", fontsize=10, ha="center")
ax.text(10, -.6, "terraces", fontsize=10, ha="center")
bare(ax)
save(fig)
