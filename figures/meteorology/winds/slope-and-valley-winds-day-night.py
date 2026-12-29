import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 2, figsize=(10, 3.9))
x = np.array([-1.5, -1.05, -0.12, 0.12, 1.05, 1.5])
y = np.array([1.0, 1.0, 0.0, 0.0, 1.0, 1.0])
for ax, day in zip(axs, (True, False)):
    ax.fill_between(x, -0.25, y, color=OCHRE if day else BLUE, alpha=0.35, lw=0)
    ax.plot(x, y, color=INK)
    c = RED if day else BLUE
    for s in (-1, 1):
        n = 0.09
        if day:
            for q in (0.22, 0.62):
                arrow(ax, (s * (0.12 + 0.93 * q - n), q + 0.05), (s * 0.28, 0.30), color=c)
            arrow(ax, (s * 0.98, 1.12), (0, 0.32), color=c)
        else:
            for q in (0.95, 0.52):
                arrow(ax, (s * (0.12 + 0.93 * q - n), q + 0.05), (-s * 0.28, -0.30), color=c)
    if day:
        arrow(ax, (0, 1.35), (0, -0.5), color=INK, lw=1.4)
        ax.plot(0, 0.22, marker="o", ms=17, mfc="none", mec=INK)
        ax.plot([-0.045, 0.045], [0.18, 0.26], color=INK, lw=1.3)
        ax.plot([-0.045, 0.045], [0.26, 0.18], color=INK, lw=1.3)
        ax.text(0, 0.55, "up the valley", ha="center", va="center", fontsize=9.5)
        ax.text(0, 1.5, "day: air warmed on the slopes", ha="center")
    else:
        arrow(ax, (0, 0.62), (0, 0.5), color=INK, lw=1.4)
        ax.plot(0, 0.22, marker="o", ms=17, mfc="none", mec=INK)
        ax.plot(0, 0.22, marker="o", ms=5, color=INK)
        ax.text(0, 0.48, "down the valley", ha="center", va="center", fontsize=9.5)
        ax.text(0, 1.5, "night: air cooled on the slopes", ha="center")
    ax.set(xlim=(-1.5, 1.5), ylim=(-0.25, 1.65))
    bare(ax)
fig.tight_layout()
save(fig)
