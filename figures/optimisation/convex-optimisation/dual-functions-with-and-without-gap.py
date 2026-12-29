import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.5))
m = np.linspace(0, 8, 100)
a.plot(m, 2 * m - m**2 / 4, color=BLUE, lw=2)
a.axhline(4, color=RED, ls="--", lw=1.6)
a.plot(4, 4, "o", color=INK)
a.text(0.1, 4.15, "$p^*=4$", color=RED)
a.text(4, 3.4, r"$\mu^*=4$", ha="center")
a.text(6.9, 2.7, r"$q(\mu)$", color=BLUE)
a.set_ylim(0, 4.8)
m = np.array([0, 0.5, 1.5])
b.plot(m, np.min([-3 * m, -1 - m, -2 + m], axis=0), color=BLUE, lw=2)
b.axhline(-1, color=RED, ls="--", lw=1.6)
b.plot(0.5, -1.5, "o", color=INK)
b.annotate("", xy=(0.5, -1.0), xytext=(0.5, -1.47), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2))
b.text(0.56, -1.27, "gap $0.5$")
b.text(0.03, -0.92, "$p^*=-1$", color=RED)
b.text(1.05, -2.7, r"$q(\mu)$", color=BLUE)
b.set_ylim(-4.6, -0.5)
for ax in (a, b):
    ax.set_xlabel(r"$\mu$")
fig.tight_layout()
save(fig)
