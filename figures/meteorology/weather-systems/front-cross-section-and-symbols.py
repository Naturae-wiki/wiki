"""Section through a warm sector (plane fronts of slope 1:75 and 1:200) and the map symbols."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, save

fig, (ax, bx) = plt.subplots(2, 1, figsize=(8, 5.4), gridspec_kw=dict(height_ratios=[2.6, 1]))
top = 9.0
xc, xw = 0, 350                       # surface positions, km
cold = [xc - 75 * top, xc]
warm = [xw, xw + 200 * top]
ax.fill([cold[0], xc, cold[0]], [top, 0, 0], color=BLUE, alpha=.18, lw=0)
ax.fill([xw, warm[1], warm[1]], [0, top, 0], color=BLUE, alpha=.10, lw=0)
ax.plot(cold, [top, 0], color=BLUE, lw=2.4)
ax.plot(warm, [0, top], color=RED, lw=2.4, ls="--")
# clouds: layers above the warm front, a tower at the cold front
for x0, x1, th, name in [(380, 900, 2.0, "nimbostratus"), (930, 1290, .9, "altostratus"),
                         (1320, 1640, .5, "cirrostratus"), (1680, 1900, .25, "cirrus")]:
    x = np.array([x0, x1])
    lo = (x - xw) / 200 + .12
    ax.fill(np.r_[x, x[::-1]], np.r_[lo, (lo + th)[::-1]], color=INK, alpha=.28, lw=0)
    ax.text(x.mean() - 25, lo.mean() + th + .3, name, ha="right", fontsize=9)
ax.fill([-95, -110, -240, -240, 150, 110, 5, -15], [1.5, 6.9, 7.6, 8.4, 8.4, 7.5, 6.8, 1.5],
        color=INK, alpha=.28, lw=0)
ax.text(165, 7.7, "cumulonimbus", fontsize=9)
for x in np.linspace(420, 860, 8):
    ax.plot([x, x - 12], [(x - xw) / 200, 0], color=INK, lw=.7, ls=":")
ax.annotate("", xy=(1270, 5.0), xytext=(190, .5), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.8,
            connectionstyle="arc3,rad=0"))
arrow(ax, (-430, .8), (230, 0), BLUE)
ax.text(-450, 1.5, "cold air", ha="center"); ax.text(165, 5.0, "warm air", ha="center")
ax.text(1500, 1.6, "cool air")
ax.text(xc, -.25, "cold front", ha="center", va="top", color=BLUE); ax.text(xw, -.25, "warm front", ha="center", va="top", color=RED)
ax.set(xlim=(-650, 1950), ylim=(0, top), ylabel="height (km)", yticks=[0, 3, 6, 9], xticks=[-500, 850, 1350, 1850])
ax.set_xticklabels(["500 km\nbehind", "500 km\nahead", "1000 km\nahead", "1500 km\nahead"])
bx.set(xlim=(0, 16), ylim=(-1.1, 1.2)); bx.set_aspect("equal"); bx.axis("off")
def tri(x, s=1, c=BLUE): bx.fill([x - .28, x + .28, x], [0, 0, .5 * s], color=c, lw=0)
def semi(x, s=1, c=RED):
    a = np.linspace(0, np.pi, 14); bx.fill(x + .28 * np.cos(a), s * .3 * np.sin(a), color=c, lw=0)
P = "#6B3F7A"
for i, name in enumerate(["cold", "warm", "stationary", "occluded"]):
    x = np.array([.6, 1.4, 2.2, 3.0]) + 4 * i
    if name == "stationary":
        for j in range(4): bx.plot([x[j] - .4, x[j] + .4], [0, 0], color=[BLUE, RED][j % 2], lw=2)
    else: bx.plot([x[0] - .4, x[-1] + .4], [0, 0], color=dict(cold=BLUE, warm=RED, occluded=P)[name], lw=2)
    for j, u in enumerate(x):
        if name == "cold": tri(u)
        if name == "warm": semi(u)
        if name == "stationary": tri(u) if j % 2 == 0 else semi(u, -1)
        if name == "occluded": tri(u, 1, P) if j % 2 == 0 else semi(u, 1, P)
    bx.text(x.mean(), -.55, name, ha="center", va="top")
fig.tight_layout()
save(fig)
