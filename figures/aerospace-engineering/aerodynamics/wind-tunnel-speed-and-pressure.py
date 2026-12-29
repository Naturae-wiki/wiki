import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Open-return low-speed tunnel. Section widths (square ducts) fix the speed through A V = const.
fig, (ax, bx) = plt.subplots(2, 1, figsize=(6.8, 5.6), layout="constrained", sharex=True)
k = np.linspace(0, 1, 13)
xs = np.r_[0, 1.5 + 2 * k, 5.5, 11.5]
hs = np.r_[3, 2 + np.cos(np.pi * k), 1, 2]
ax.set_aspect("equal")
ax.axis("off")
for s in (1, -1):
    ax.plot(xs, s * hs / 2, color=INK, lw=2)
for x in (0.35, 0.65, 0.95):
    ax.plot([x, x], [-1.5, 1.5], color=INK, lw=1, ls=":")
arrow(ax, (-1.3, 0), (1.1, 0), BLUE)
ax.fill([4.1, 4.75, 4.75, 4.1], [0.06, 0.0, -0.03, -0.05], facecolor=RED, edgecolor=RED)
ax.plot([4.4, 4.4], [-0.5, 0], color=INK, lw=1)
ax.plot([11.1, 11.1], [-0.9, 0.9], color=INK, lw=3)
for x, y, t in ((0.75, 1.65, "screens"), (3.65, -1.25, "contraction"), (4.5, 0.65, "test section"), (8.2, 0.9, "diffuser"), (11.1, 1.15, "fan")):
    ax.text(x, y, t, ha="center")
x = np.linspace(0, 11, 111)
v = 1 / np.interp(x, xs, hs)**2
bx.plot(x, v, color=BLUE)
bx.plot(x, -v**2, color=RED, ls="--")
bx.axhline(0, color=INK, lw=0.8)
bx.text(6.9, 0.78, r"speed $v/V$", color=BLUE)
bx.text(6.9, -0.85, r"static pressure $(p-p_0)/q$", color=RED)
bx.set(xlim=(-1.4, 11.8), ylim=(-1.1, 1.1), xticks=[], yticks=[-1, 0, 1], xlabel="distance along the tunnel")
bx.spines["bottom"].set_visible(False)
save(fig)
