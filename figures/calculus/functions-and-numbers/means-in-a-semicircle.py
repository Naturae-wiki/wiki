import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

a, b = 4, 1
R = (a + b) / 2
h = np.sqrt(a * b)
fig, ax = plt.subplots(figsize=(6, 3.8))
t = np.linspace(0, np.pi, 100)
ax.plot(R + R * np.cos(t), R * np.sin(t), color=INK)
ax.plot([0, a + b], [0, 0], color=INK)
ax.plot([a, a], [0, h], color=RED)
ax.plot([R, R], [0, R], color=BLUE)
ax.plot([0, a, a + b], [0, h, 0], color=INK, lw=0.8, ls="--")
ax.plot([0, R, a, a + b], [0] * 4, "o", color=INK, ms=4)
ax.text(R - 0.1, 1.75, r"$\frac{a+b}{2}$", color=BLUE, ha="right", va="center", fontsize=15)
ax.text(a - 0.08, 0.7, r"$\sqrt{ab}$", color=RED, ha="right", va="center")
for x0, x1, s in ((0, a, "$a=4$"), (a, a + b, "$b=1$")):
    ax.annotate("", (x0, -0.25), (x1, -0.25), arrowprops=dict(arrowstyle="<->", color=INK, lw=1, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, -0.35, s, ha="center", va="top")
ax.set_ylim(-0.8, 2.7)
bare(ax)
save(fig)
