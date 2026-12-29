import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Wilson cycle: six schematic sections, not to scale.
fig, axs = plt.subplots(2, 3, figsize=(10, 4.3))
SEA, CON, OCE = "#cfe0ea", "#d9b98a", "#6d6a66"


def cont(ax, x0, x1, l=0.0, r=0.0):
    """continent from x0 to x1 (tops), with sloping margins l and r at the sides"""
    ax.fill([x0, x1, x1 + r, x1, x0, x0 - l], [0.25, 0.25, -0.45, -0.9, -0.9, -0.45], fc=CON, ec=INK, lw=1)


def sea(ax, x0, x1):
    ax.fill([x0, x1, x1, x0], [0.1, 0.1, -0.35, -0.35], fc=SEA, ec="none", zorder=0)


def floor(ax, x0, x1):
    ax.fill([x0, x1, x1, x0], [-0.35, -0.35, -0.55, -0.55], fc=OCE, ec="none", zorder=0)


def slab(ax, x, s):
    d = np.array([[0, -0.35], [0.15, -0.55], [1.0, -1.45], [1.15, -1.3], [0.35, -0.35]])
    ax.fill(x + s * d[:, 0], d[:, 1], fc=OCE, ec="none", zorder=3)


def volc(ax, x):
    ax.fill([x - 0.22, x, x + 0.22], [0.25, 0.62, 0.25], fc=RED, ec=INK, lw=0.8)


T = ["1  rift", "2  narrow sea", "3  wide ocean", "4  subduction begins", "5  ocean closes", "6  collision"]
for ax, t in zip(axs.flat, T):
    ax.set_xlim(-5, 5)
    ax.set_ylim(-1.75, 1.35)
    ax.axis("off")
    ax.text(-5, 1.02, t, fontweight="bold")
a = axs.flat
# 1
a[0].fill([-5, -0.7, -0.35, 0.35, 0.7, 5, 5, 0.8, 0, -0.8, -5], [0.25, 0.25, -0.1, -0.1, 0.25, 0.25, -0.9, -0.9, -0.6, -0.9, -0.9], fc=CON, ec=INK, lw=1)
arrow(a[0], (0, -1.6), (0, 0.8), color=RED)
# 2
sea(a[1], -1.2, 1.2); floor(a[1], -1.2, 1.2)
cont(a[1], -5, -0.9, 0, 0.4); cont(a[1], 0.9, 5, 0.4, 0)
arrow(a[1], (0, -1.6), (0, 0.9), color=RED)
# 3
sea(a[2], -3.4, 3.4); floor(a[2], -3.4, 3.4)
cont(a[2], -5, -3, 0, 0.6); cont(a[2], 3, 5, 0.6, 0)
a[2].fill([-0.5, 0, 0.5], [-0.35, -0.15, -0.35], fc=OCE, ec="none")
arrow(a[2], (0, -1.6), (0, 0.9), color=RED)
# 4
sea(a[3], -3.1, 2.9); floor(a[3], -3.1, 2.2)
cont(a[3], -5, -2.8, 0, 0.6); cont(a[3], 2.6, 5, 0.1, 0)
slab(a[3], 2.1, 1); volc(a[3], 3.5)
a[3].fill([-0.9, -0.4, 0.1], [-0.35, -0.15, -0.35], fc=OCE, ec="none")
# 5
sea(a[4], -1.2, 1.2); floor(a[4], -1.2, 0.8)
cont(a[4], -5, -0.9, 0, 0.5); cont(a[4], 1.2, 5, 0.1, 0)
slab(a[4], 0.7, 1); volc(a[4], 2.1)
# 6
a[5].fill([-5, -1.6, -0.6, 0.1, 0.8, 1.8, 5, 5, 1.9, 0.1, -1.7, -5], [0.25, 0.3, 0.75, 0.6, 0.8, 0.3, 0.25, -0.9, -0.95, -1.6, -0.95, -0.9], fc=CON, ec=INK, lw=1)
a[5].plot([0.1, -0.15, 0.3], [0.6, -0.4, -1.55], color=OCE, lw=4)
a[5].text(0.45, -0.45, "suture", va="center")
for i in (0, 1, 2):
    arrow(a[i], (-1.6 if i < 2 else -3.2, 0.75), (-1.2, 0)); arrow(a[i], (1.6 if i < 2 else 3.2, 0.75), (1.2, 0))
for i in (3, 4, 5):
    x = 4.4 if i != 5 else 3.6
    arrow(a[i], (-4.4 if i != 5 else -3.6, 0.75), (1.2, 0)); arrow(a[i], (x+.5, 0.75), (-1.2, 0))
fig.tight_layout()
save(fig)
