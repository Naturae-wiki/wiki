import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 3, figsize=(7.5, 2.8), sharey=True)
for ax, (j, k, c) in zip(axs, [(0, 0, BLUE), (1, 1, RED), (2, 1, GREEN)]):
    a, w, h = k*2.0**-j, 2.0**-j, 2**(j/2)
    ax.axhline(0, color=INK, lw=.6)
    ax.plot([-.1, a, a, a+w/2, a+w/2, a+w, a+w, 1.1], [0, 0, h, h, -h, -h, 0, 0], color=c, lw=2)
    ax.set_xlim(-.1, 1.1); ax.set_ylim(-2.3, 2.6)
    ax.set_xticks([0, .5, 1]); ax.set_xlabel("$x$")
    ax.text(.62 if j == 2 else .5, 2.15, rf"$\psi_{{{j},{k}}}$", color=c, ha="center")
save(fig)
