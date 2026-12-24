import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.6, 3.2))
u = np.r_[1 / np.linspace(1, 0.2, 60), np.linspace(5, 2 * np.pi * 8.25, 139)[1:]]
ax.plot(1 / u, np.sin(u), color=INK, lw=1.2)
k = np.arange(0, 8)
ax.plot(1 / (np.pi / 2 + 2 * np.pi * k), np.ones(8), "o", color=RED, ms=4)
ax.plot([0], [0], "o", color=BLUE, ms=6, zorder=5)
ax.set_xlim(-0.03, 1.02)
ax.set_ylim(-1.2, 1.25)
ax.set_xlabel("$x$")
ax.set_ylabel(r"$\sin(1/x)$")
save(fig)
