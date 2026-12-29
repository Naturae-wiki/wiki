import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: plan view of a ridge-transform-ridge system and its fracture zones (sketch).
# Right: step in sea-floor depth across a fracture zone from d = 2500 + 350 sqrt(t).
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.1), gridspec_kw=dict(width_ratios=[1.45, 1]))
a, W, H = 1.5, 5.0, 2.2
shade = ["#f3e6cd", "#e2d3b8", "#cdbfa8", "#b5aa99"]
for y0, y1, xr in ((0, H, a), (-H, 0, -a)):
    for k in (3, 2, 1, 0):
        w = 1.5 * (k + 1) + (3 if k == 3 else 0)
        ax.fill([max(-W, xr - w), min(W, xr + w)] + [min(W, xr + w), max(-W, xr - w)], [y0, y0, y1, y1],
                fc=shade[k], ec=INK, lw=0.4)
    for d in (-0.05, 0.05):
        ax.plot([xr + d] * 2, [y0, y1], color=INK, lw=1.8)
ax.plot([-W, -a], [0, 0], color=INK, lw=1.8, ls="--")
ax.plot([a, W], [0, 0], color=INK, lw=1.8, ls="--")
ax.plot([-a, a], [0, 0], color=RED, lw=4)
ax.plot([-1.1, -0.6, -0.15, 0.4, 1.0], [0.0] * 5, "x", color=INK, ms=8, mew=1.6)
arrow(ax, (0.55, 0.42), (-1.1, 0), color=RED)
arrow(ax, (-0.55, -0.42), (1.1, 0), color=RED)
for x, y, s in ((-3.2, 1.2, -1), (3.4, 1.2, 1), (-3.4, -1.2, -1), (3.2, -1.2, 1)):
    arrow(ax, (x - s * 0.5, y), (s, 0))
ax.text(a, H + 0.1, "ridge", ha="center"); ax.text(-a, -H - 0.12, "ridge", ha="center", va="top")
ax.text(0, 0.62, "transform", color=RED, ha="center")
ax.text(-3.35, 0.14, "fracture zone", ha="center"); ax.text(3.35, -0.14, "fracture zone", ha="center", va="top")
ax.set_xlim(-W, W); ax.set_ylim(-2.7, 2.65); bare(ax)
t = np.linspace(0, 80, 60)
bx.fill_between([0, 80], 800, 1200, color=OCHRE, alpha=0.25, lw=0)
for d, c, ls in ((25, RED, "-"), (10, BLUE, "--")):
    bx.plot(t, 350 * (np.sqrt(t + d) - np.sqrt(t)), color=c, ls=ls, lw=2)
bx.text(33, 705, "25 million years", color=RED)
bx.text(4.5, 60, "10 million years", color=BLUE)
bx.text(78, 1000, "Mendocino,\nobserved", ha="right", va="center")
bx.set_xlim(0, 80); bx.set_ylim(0, 1800)
bx.set_xticks([0, 20, 40, 60, 80]); bx.set_yticks([0, 600, 1200, 1800])
bx.set_xlabel("age of the younger side (million years)")
bx.set_ylabel("depth step (m)")
fig.tight_layout()
save(fig)
