"""Stommel's gyre with constant and with varying Coriolis parameter, and the Munk velocity profile."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

x = np.r_[np.linspace(0, .3, 25), np.linspace(.33, 1, 22)]
y = np.linspace(0, 1, 26)


def stommel(a):
    """psi'' - pi^2 psi + a psi' = -1 (times sin pi y), psi = 0 at x = 0, 1; a = width of the basin / delta_S."""
    A, B = (-a + np.sqrt(a * a + 4 * np.pi**2)) / 2, (-a - np.sqrt(a * a + 4 * np.pi**2)) / 2
    p = (1 - np.exp(B)) / (np.exp(A) - np.exp(B))
    return (1 - p * np.exp(A * x) - (1 - p) * np.exp(B * x)) / np.pi**2


fig, ax = plt.subplots(1, 3, figsize=(8.2, 3.1))
for k, (a, name) in enumerate([(0, "constant $f$"), (15, r"$f=f_0+\beta y$")]):
    psi = np.outer(np.sin(np.pi * y), stommel(a))
    ax[k].contour(x, y, psi / psi.max(), levels=np.arange(.1, 1, .2), colors=RED if k else BLUE, linewidths=1.2)
    for s in ("top", "right"):
        ax[k].spines[s].set_visible(True)
    ax[k].set(xticks=[], yticks=[], xlabel="east →", aspect="equal")
    ax[k].text(.5, 1.03, name, ha="center", va="bottom", fontsize=9, transform=ax[k].transAxes)
ax[0].set_ylabel("north ↑")
arrow(ax[0], (.5, .90), (.12, 0), color=BLUE)
arrow(ax[1], (.5, .90), (.12, 0), color=RED)
s = np.linspace(0, 8, 81)
v = 2 / np.sqrt(3) * np.exp(-s / 2) * np.sin(np.sqrt(3) / 2 * s)
ax[2].plot(s, v, color=RED)
ax[2].axhline(0, color=INK, lw=.7)
ax[2].set(xlabel=r"$x/\delta_\mathrm{M}$", ylabel=r"$v\,\delta_\mathrm{M}H/T$", xlim=(0, 8), yticks=[0, .2, .4], xticks=[0, 2, 4, 6, 8])
fig.tight_layout()
save(fig)
