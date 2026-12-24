import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (l, r) = plt.subplots(1, 2, figsize=(7.6, 3.3), sharey=True, gridspec_kw=dict(width_ratios=[1, 2]))
left = lambda x: 2 * x / (1 + x**2)
right = lambda u: 1 / (1 + u)
cuts = np.array([0, 0.5, 1, 1.5, 2])
for i, col in enumerate((BLUE, OCHRE, GREEN, RED)):
    a, b = cuts[i], cuts[i + 1]
    x = np.linspace(a, b, 25)
    u = np.linspace(a**2, b**2, 25)
    l.fill_between(x, left(x), color=col, alpha=0.45, lw=0)
    r.fill_between(u, right(u), color=col, alpha=0.45, lw=0)
x = np.linspace(0, 2, 80)
u = np.linspace(0, 4, 80)
l.plot(x, left(x), color=INK)
r.plot(u, right(u), color=INK)
l.set_xticks([0, 1, 2])
r.set_xticks([0, 0.25, 1, 2.25, 4], ["0", "0.25", "1", "2.25", "4"])
l.set_yticks([0, 0.5, 1])
l.set_xlabel("$x$")
r.set_xlabel("$u=x^2$")
l.text(1, 1.08, "$2x/(1+x^2)$", ha="center", fontsize=11)
r.text(1.3, 0.62, "$1/(1+u)$", fontsize=11)
l.set_xlim(0, 2)
r.set_xlim(0, 4)
l.set_ylim(0, 1.2)
fig.tight_layout()
save(fig)
