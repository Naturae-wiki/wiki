import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Same strain ellipse (axial ratio 4, constant area) reached by pure shear and by simple shear.
fig, axs = plt.subplots(1, 3, figsize=(8.4, 3.5), gridspec_kw=dict(width_ratios=[1.15, 2.1, 2.5]))
sq = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1], [-1, -1]], float).T
t = np.linspace(0, 2 * np.pi, 61)
circ = .9 * np.array([np.cos(t), np.sin(t)])
hinge = .9 * np.array([[-1, 1], [0, 0]]).astype(float)
med = .9 * np.array([[0, 0], [-1, 1]]).astype(float)
cases = [("before", np.eye(2)), ("pure shear", np.diag([2, .5])), ("simple shear", np.array([[1, 1.5], [0, 1]]))]
for ax, (name, F) in zip(axs, cases):
    ax.plot(*(F @ sq), color=INK, lw=1.4)
    x, y = F @ circ
    ax.fill(x, y, color=OCHRE, alpha=.25, lw=0)
    ax.plot(x, y, color=INK, lw=1.4)
    if name == "before":
        ax.plot(*(F @ hinge), color=BLUE, lw=1.8)
        ax.plot(*(F @ med), color=BLUE, lw=1.8, ls="--")
    else:
        U, s, _ = np.linalg.svd(F)
        for k, ls in ((0, "-"), (1, "--")):
            v = .9 * s[k] * U[:, k]
            ax.plot([-v[0], v[0]], [-v[1], v[1]], color=RED, lw=1.8, ls=ls)
    ax.set_title(name, y=1.0)
    bare(ax)
    ax.set_ylim(-1.75, 1.35)
    ax.set_xlim(*{"before": (-1.35, 1.35), "pure shear": (-2.7, 2.7), "simple shear": (-2.7, 2.7)}[name])
arrow(axs[1], (0, 1.2), (0, -.55)); arrow(axs[1], (0, -1.2), (0, .55))
arrow(axs[1], (2.08, 0), (.55, 0), lw=1.4); arrow(axs[1], (-2.08, 0), (-.55, 0), lw=1.4)
arrow(axs[2], (.2, 1.16), (1.6, 0)); arrow(axs[2], (-.2, -1.16), (-1.6, 0))
axs[1].text(0, -1.65, "axes fixed", ha="center", fontsize=10)
axs[2].text(0, -1.65, "axes turn, 27° from shear plane", ha="center", fontsize=10)
save(fig)
