import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

flag = np.array([[0, 0], [0, 1.6], [0.9, 1.25], [0.12, 0.9], [0.12, 0]])


def rot(t):
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])


mirror = np.array([[1, 0], [0, -1]])
start = flag + [0.3, 0.4]
images = [
    ("translation", start + [2.0, 0.5]),
    ("rotation", start @ rot(np.radians(100)).T),
    ("reflection", start @ mirror.T),
    ("glide reflection", start @ mirror.T + [1.9, 0]),
]
fig, axes = plt.subplots(1, 4, figsize=(9, 3.4))
for ax, (name, img) in zip(axes, images):
    ax.fill(*start.T, facecolor="none", edgecolor=INK, lw=1.6)
    ax.fill(*img.T, facecolor=BLUE, edgecolor=BLUE, lw=1.6, alpha=0.85)
    if name == "rotation":
        ax.plot(0, 0, "o", color=RED)
        ax.set_xlim(-2.4, 1.4)
    else:
        ax.set_xlim(-0.2, 3.6)
    if "reflection" in name:
        ax.plot([-0.1, 3.5], [0, 0], "--", color=RED, lw=1.5)
    if name == "translation":
        arrow(ax, start[0], img[0] - start[0], color=RED, lw=1.5)
    if name == "glide reflection":
        arrow(ax, (1.3, 0.25), (1.9, 0), color=RED, lw=1.5)
    ax.set_ylim(-2.2, 2.8)
    ax.text(np.mean(ax.get_xlim()), -2.7, name, ha="center")
    bare(ax)
save(fig)
