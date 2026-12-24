import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.6), sharey=True)
x = np.linspace(0, 2 * np.pi, 190)
for n, c, w in ((16, OCHRE, 1.0), (4, BLUE, 1.5), (1, RED, 2.2)):
    a.plot(x, np.sin(n * x), color=c, lw=w, label=f"$n={n}$")
for n, c in ((1, OCHRE), (6, BLUE), (44, RED)):
    b.plot(x, np.sin(x + n), color=c, lw=2, label=f"$n={n}$")
b.plot(x, np.sin(x), color=INK, lw=1.2, ls="--", label=r"$\sin x$")
for s in (a, b):
    s.set_xticks([0, np.pi, 2 * np.pi], ["0", r"$\pi$", r"$2\pi$"])
    s.set_xlabel("$x$")
    s.set_ylim(-1.1, 1.75)
    s.set_yticks([-1, 0, 1])
    s.legend(loc="upper center", ncol=2 if s is b else 3, frameon=False, fontsize=9, columnspacing=1)
fig.tight_layout()
save(fig)
