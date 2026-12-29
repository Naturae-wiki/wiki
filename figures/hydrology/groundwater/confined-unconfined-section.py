import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

x = np.linspace(0, 100, 51)
ground = np.interp(x, [0, 14, 30, 60, 100], [58, 52, 49.5, 44, 33])
top = np.interp(x, [0, 14, 40, 100], [62, 52, 22, 12])       # top of confined aquifer
clay = np.interp(x, [0, 14, 22, 46, 100], [70, 58, 50.7, 29, 19])   # top of confining layer
base = np.interp(x, [0, 14, 40, 100], [44, 34, 7, -3])
wt = np.interp(x, [0, 32, 60, 100], [48, 41.7, 38.5, 30])
ps = np.interp(x, [6, 100], [45, 37])
g = lambda a: np.interp(a, x, ground)
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.fill_between(x, -10, base, color=INK, alpha=0.2, lw=0)
ax.fill_between(x, base, np.minimum(top, ground), color=OCHRE, alpha=0.18, lw=0)
ax.fill_between(x, base, np.minimum(np.minimum(top, ground), np.where(x < 24, ps + 0.0, 99)), color=BLUE, alpha=0.28, lw=0)
ax.fill_between(x, np.minimum(top, ground), np.minimum(clay, ground), color=INK, alpha=0.5, lw=0)
ax.fill_between(x, clay, ground, where=ground >= clay, color=OCHRE, alpha=0.18, lw=0)
ax.fill_between(x, clay, wt, where=wt >= clay, color=BLUE, alpha=0.28, lw=0)
m = wt >= clay
ax.plot(x[m], wt[m], color=BLUE, lw=1.5)
o = (ps <= top) & (x < 24)
ax.plot(x[o], ps[o], color=BLUE, lw=1.5)
ax.plot(x, ground, color=INK, lw=2)
ax.plot(x[~o & (x > 6)], ps[~o & (x > 6)], color=RED, ls="--", lw=1.6)
ax.fill_between([48, 58], [42.4] * 2, [41.2] * 2, color=INK, alpha=0.7, lw=0)
xx = np.linspace(48, 58, 21)
ax.fill_between(xx, 42.4, 42.4 + 1.4 * (1 - ((xx - 53) / 5) ** 2), color=BLUE, alpha=0.8, lw=0)
ax.annotate("perched water", (53, 43.2), (56, 53), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
for a, bot, lev, name in ((40, 36.5, np.interp(40, x, wt), "A"), (32, 24, np.interp(32, x, ps), "B"), (90, 4, g(90) + 1, "C")):
    ax.fill_between([a - .7, a + .7], bot, g(a) + 1, color="white", lw=0, zorder=3)
    ax.fill_between([a - .7, a + .7], bot, lev, color=BLUE, lw=0, zorder=4)
    for s in (-.7, .7):
        ax.plot([a + s] * 2, [bot, g(a) + 1], color=INK, lw=1, zorder=5)
    ax.text(a, g(a) + (4.5 if name == "C" else 2), name, ha="center", weight="bold")
ax.text(66, 9.5, "confined aquifer", ha="center", va="center")
ax.text(66, 21.3, "confining layer", ha="center", va="center", color="white")
ax.text(66, 30.5, "unconfined aquifer", ha="center", va="center")
ax.text(12, 62, "recharge at outcrop", va="center")
for a in (4, 8):
    arrow(ax, (a, 65), (0, -7), BLUE, 1.5)
ax.text(101, 37, "potentiometric\nsurface", color=RED, va="center")
ax.text(101, 29, "water table", color=BLUE, va="center")
ax.text(24, 1, "low-permeability rock", ha="center")
ax.set_xlim(0, 124); ax.set_ylim(-10, 66); ax.axis("off")
save(fig)
