"""Computed map patterns on flat ground: plunging folds, a faulted dipping sequence, an angular unconformity."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.5))
C = ["#8f8579", "#c9b99a", "#e6d6ae", "#dfe5e8", "#ffffff"]
def symbol(ax, x, y, vx, vy, txt, L=0.42):
    n = np.hypot(vx, vy); vx, vy = vx / n, vy / n
    ax.plot([x - L * vy, x + L * vy], [y + L * vx, y - L * vx], color=RED, lw=2, zorder=6)
    ax.plot([x, x + 0.6 * L * vx], [y, y + 0.6 * L * vy], color=RED, lw=2, zorder=6)
    ax.text(x + 1.75 * L * vx, y + 1.45 * L * vy, txt, color=RED, ha="center", va="center", fontsize=10, weight="bold", zorder=6,
            bbox=dict(fc="white", ec="none", pad=0.6))
x = np.linspace(-1, 11, 41)
lev = [-9, -1.6, -0.6, 0.4, 1.4, 9]                 # heights of the unit boundaries in the pile
def units(ax, ytop):
    """Paint the units from the youngest down; ytop(v) is the trace of the boundary at height v."""
    ax.set_facecolor(C[4])
    for i in (3, 2, 1, 0):
        ax.fill(np.r_[x, 11, -1], np.r_[ytop(lev[i + 1]), -9, -9], fc=C[i], ec=INK, lw=1.2)
# (a) height in the pile at flat ground is p (y - 4) - A cos k(x - 3): folds plunging towards the top
A, p, k = 1.0, 0.45, 2 * np.pi / 7
units(axs[0], lambda v: 4 + (v + A * np.cos(k * (x - 3))) / p)
for xa, up in ((3, True), (6.5, False)):
    axs[0].plot([xa, xa], [0.3, 7.7], color=BLUE, lw=1.6, ls="--")
    axs[0].annotate("", xy=(xa, 7.8), xytext=(xa, 7.0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2))
    axs[0].text(xa, 0.45, "anticline" if up else "syncline", color=BLUE, ha="center", fontsize=9,
                bbox=dict(fc="white", ec="none", pad=0.8))
axs[0].set_title("Plunging folds")
# (b) beds dipping towards the top of the map; fault across strike; right-hand block raised
ax = axs[1]
s = np.tan(np.radians(30))
throw = 1.0
for x0, x1, t in ((0, 5, 0.0), (5, 10, throw)):
    y = [-20] + [v / s + 4 + t / s for v in lev[1:-1]] + [30]
    for i in range(5):
        ax.fill([x0, x1, x1, x0], [y[i], y[i], y[i + 1], y[i + 1]], fc=C[i], ec=INK, lw=0.8)
ax.plot([5, 5], [0, 8], color=INK, lw=3.2)
ax.text(4.75, 0.45, "down", ha="right", fontsize=10, bbox=dict(fc="white", ec="none", pad=0.8))
ax.text(5.3, 0.45, "up", ha="left", fontsize=10, bbox=dict(fc="white", ec="none", pad=0.8))
symbol(ax, 2.0, 4.0, 0, 1, "30")
symbol(ax, 8.0, 4.0 + throw / s, 0, 1, "30")
ax.set_title("Fault")
# (c) older beds cut off by gently dipping younger beds
ax = axs[2]
u = np.radians(35)
units(ax, lambda v: 1.5 + (v / 0.62 - (x - 4.6) * np.sin(u)) / np.cos(u))
yb = 5.2 + 0.05 * np.linspace(0, 10, 2)
xb = np.linspace(0, 10, 2)
ax.fill_between(xb, yb, 9, fc="#f3e3df", ec=INK, lw=0, zorder=4)
ax.plot(xb, yb, color=RED, lw=3, zorder=5)
ax.text(5, 7.1, "6", ha="center", fontsize=10, zorder=6)
symbol(ax, 3.9, 2.6, np.sin(u), np.cos(u), "40")
symbol(ax, 8.6, 6.0, -0.05, 1, "3")
ax.set_title("Unconformity")
for ax, pts in zip(axs, ([(3, 1.4), (3, 3.9), (3, 6), (4.1, 6.7), (6.5, 6.6)],
                          [(1, .6), (1, 2.1), (1, 3.9), (1, 5.5), (1, 7.2)],
                          [(.7, .5), (1.6, 1.5), (2.5, 3.0), (5.2, 3.0), (8, 3.6)])):
    for n, (px, py) in enumerate(pts):
        ax.text(px, py, n + 1, ha="center", va="center", zorder=6, bbox=dict(boxstyle="square", fc="white", ec=INK, lw=0.8, pad=0.2))
for ax in axs:
    ax.set_xlim(0, 10); ax.set_ylim(0, 8); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(True)
fig.text(0.5, 0.03, "1 oldest, 6 youngest", ha="center")
fig.tight_layout(rect=(0, 0.08, 1, 1))
save(fig)
