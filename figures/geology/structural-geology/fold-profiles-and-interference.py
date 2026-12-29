"""Parallel and similar fold profiles with dip isogons, and dome-and-basin interference."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.9), gridspec_kw=dict(width_ratios=[1, 1, .95]))
x = np.linspace(-3, 1, 41)
k, amp = np.pi / 2, .5
y, dy = amp * np.cos(k * x), -amp * k * np.sin(k * x)
nx, ny = -dy / np.hypot(1, dy), 1 / np.hypot(1, dy)
for ax, title, parallel in ((axs[0], "parallel (class 1B)", True), (axs[1], "similar (class 2)", False)):
    for h, c in zip((-.6, -.2, .2, .6), (INK, OCHRE, OCHRE, INK)):
        ax.plot(x + h * nx if parallel else x, y + h * ny if parallel else y + h, color=c, lw=2)
    for i in range(5, 41, 5):
        a, b = -.6, .6
        if parallel:
            ax.plot([x[i] + a * nx[i], x[i] + b * nx[i]], [y[i] + a * ny[i], y[i] + b * ny[i]], "--", color=BLUE, lw=.9)
        else:
            ax.plot([x[i], x[i]], [y[i] + a, y[i] + b], "--", color=BLUE, lw=.9)
    ax.set_title(title, fontsize=11)
    ax.text(0, 1.22, "antiform", ha="center", fontsize=9)
    ax.text(-2, -1.5, "synform", ha="center", fontsize=9)
    ax.text(-.9, -1.35, "limb", fontsize=9, ha="center")
    ax.plot([-.93, -1], [-1.12, -.72], color=INK, lw=.7)
    ax.set(xlim=(-3.5, 1.5), ylim=(-1.75, 1.75))
    bare(ax)
ax = axs[2]
g = np.linspace(-.6, 2.6, 27)
X, Y = np.meshgrid(g, g)
Z = np.cos(np.pi * X) + np.cos(np.pi * Y)  # height of the folded surface
ax.contour(X, Y, Z, levels=[-1.5, -.8, -.1, .6, 1.3], colors=INK, linewidths=1.2, linestyles=["--", "--", "--", "-", "-"])
for i in (0, 1, 2):
    for j in (0, 1, 2):
        if i % 2 == j % 2:
            ax.text(i, j, "B" if i % 2 else "D", ha="center", va="center", fontsize=11, color=BLUE if i % 2 else RED)
ax.set_title("two sets: map", fontsize=11)
bare(ax)
fig.tight_layout()
save(fig)
