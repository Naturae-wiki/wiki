import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (p, q) = plt.subplots(1, 2, figsize=(8.4, 3.6))
x = np.linspace(0.02, 4, 100)
p.plot(x, (1 - np.cos(x)) / x**2, color=BLUE, label="$f/g$")
p.plot(x, np.sin(x) / (2 * x), color=RED, ls="--", label="$f'/g'$")
p.plot([0], [0.5], "o", mfc="white", mec=INK)
p.set_xlabel("$x$")
p.set_ylim(-0.15, 0.62)
p.legend(loc="lower left")
x = np.linspace(1, 40, 190)
q.plot(x, 1 + np.sin(x) / x, color=BLUE, label="$f/g$")
q.plot(x, 1 + np.cos(x), color=RED, ls="--", lw=1.2, label="$f'/g'$")
q.set_xlabel("$x$")
q.set_ylim(-0.15, 2.75)
q.legend(loc="upper right", ncol=2)
fig.tight_layout()
save(fig)
