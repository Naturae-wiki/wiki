import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7, 3.8))


def node(x, y, s, col=INK):
    ax.text(x, y, s, ha="center", va="center", fontsize=15, color=col)


def rule(x0, x1, y, s):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.3)
    ax.text(x1 + 0.12, y, s, ha="left", va="center", fontsize=12, color=BLUE)


node(3.2, 4, r"$A\to B$")
node(5.2, 4, r"$[A]^1$", RED)
rule(2.6, 5.7, 3.5, r"$\to$ elimination")
node(4.1, 3, r"$B$")
node(1.4, 3, r"$[\neg B]^2$", RED)
rule(0.8, 4.6, 2.5, r"$\neg$ elimination")
node(2.7, 2, r"$\bot$")
rule(2.0, 3.4, 1.5, r"$\neg$ introduction, discharges 1")
node(2.7, 1, r"$\neg A$")
rule(1.8, 3.6, 0.5, r"$\to$ introduction, discharges 2")
node(2.7, 0, r"$\neg B\to\neg A$")
ax.set_xlim(0.5, 8)
ax.set_ylim(-0.4, 4.4)
ax.axis("off")
save(fig)
