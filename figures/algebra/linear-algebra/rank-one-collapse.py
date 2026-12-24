import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A = np.array([[1, 1], [0.5, 0.5]])
cols = {-2: OCHRE, -1: GREEN, 0: INK, 1: BLUE, 2: RED}
fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.7))
b.plot([-2.7, 2.7], [-1.35, 1.35], color=INK, lw=1, alpha=0.5)
for ax in (a, b):
    ax.axhline(0, color=INK, lw=0.5, alpha=0.6)
    ax.axvline(0, color=INK, lw=0.5, alpha=0.6)
for c, col in cols.items():
    # the line x + y = c, drawn between two of its points
    p = np.array([[c / 2 - 1.7, c / 2 + 1.7], [c / 2 + 1.7, c / 2 - 1.7]])
    a.plot(p[0], p[1], color=col, lw=4 if c == 0 else 2)
    img = A @ p
    b.plot(img[0], img[1], "o", color=col, ms=8)
a.text(-1.85, 1.95, "kernel", ha="right", va="center")
b.text(2.7, 1.55, "image", ha="center", va="bottom")
for ax in (a, b):
    bare(ax)
    ax.set_xlim(-3.2, 3.2)
    ax.set_ylim(-2.9, 2.9)
save(fig)
