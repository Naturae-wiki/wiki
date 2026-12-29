import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

x = np.linspace(0, np.pi, 90)
fig, ax = plt.subplots(figsize=(6, 3.6))
for t, c in ((0, INK), (0.1, RED), (0.3, OCHRE), (1, BLUE)):
    ax.plot(x, np.exp(-t) * np.sin(x) + 0.5 * np.exp(-9 * t) * np.sin(3 * x), color=c, label=rf"$t={t}$")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$u(t,x)$")
ax.set_xticks([0, np.pi / 2, np.pi], ["0", r"$\pi/2$", r"$\pi$"])
ax.set_xlim(0, np.pi)
ax.set_ylim(0, 1.65)
ax.legend(ncol=4, loc="upper center", frameon=False)
save(fig)
