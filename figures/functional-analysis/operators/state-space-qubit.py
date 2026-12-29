import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.4, 4.4))
s = np.linspace(0, 2 * np.pi, 120)
ax.fill(np.cos(s), np.sin(s), color=BLUE, alpha=0.12, lw=0)
ax.plot(np.cos(s), np.sin(s), color=BLUE, lw=2)
arrow(ax, (-1.3, 0), (2.6, 0), lw=1)
arrow(ax, (0, -1.3), (0, 2.6), lw=1)
ax.text(1.33, -0.05, r"$x$")
ax.text(0.06, 1.28, r"$z$")
p1 = np.array([np.sin(0.5), np.cos(0.5)])
p2 = np.array([np.sin(2.4), np.cos(2.4)])
m = 0.75 * p1 + 0.25 * p2
ax.plot(*zip(p1, p2), color=OCHRE, lw=1.5)
ax.plot(*zip(p1, p2), "o", color=RED)
ax.plot(*m, "o", color=GREEN)
ax.text(p1[0] + 0.07, p1[1] + 0.05, r"$P_1$", color=RED)
ax.text(p2[0] + 0.07, p2[1] - 0.12, r"$P_2$", color=RED)
ax.text(m[0] - 0.18, m[1] - 0.04, r"$\rho$", color=GREEN)
ax.set_xlim(-1.45, 1.5)
ax.set_ylim(-1.45, 1.5)
bare(ax)
save(fig)
