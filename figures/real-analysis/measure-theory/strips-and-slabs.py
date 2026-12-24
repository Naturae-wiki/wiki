import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.8), sharey=True)
x = np.linspace(0, 1, 100)
g = np.arange(4) / 4
a.bar(g, g**2, width=0.25, align="edge", color=BLUE, alpha=0.35, edgecolor=BLUE)
for k, c in zip((1, 2, 3), (BLUE, GREEN, OCHRE)):
    left = np.sqrt(k / 4)
    b.barh((k - 1) / 4, 1 - left, height=0.25, left=left, align="edge", color=c, alpha=0.35, edgecolor=c)
for ax, lab in ((a, "(a)"), (b, "(b)")):
    ax.plot(x, x**2, color=RED)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("$x$")
    ax.text(0.04, 0.92, lab)
a.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "0.25", "0.5", "0.75", "1"])
b.set_xticks([0, 0.5, np.sqrt(0.5), np.sqrt(0.75), 1], ["0", "0.5", "0.71", "0.87", "1"])
a.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "1/4", "1/2", "3/4", "1"])
a.text(0.42, 0.55, "$y = x^2$", color=RED)
fig.tight_layout()
save(fig)
