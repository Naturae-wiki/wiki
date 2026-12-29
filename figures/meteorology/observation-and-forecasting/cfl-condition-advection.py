"""CFL condition: domain of dependence of the upwind scheme, and a pulse advected with three Courant numbers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.9), gridspec_kw=dict(width_ratios=[1, 1.35]))
pts = [(i, j) for j in range(4) for i in range(5)]
for used in (True, False):
    q = np.array([(i, j) for i, j in pts if (i >= 1 + j) == used])
    a.plot(q[:, 0], q[:, 1], "o", ms=7, mfc=INK if used else "white", mec=INK)
a.fill([4, 1, 4], [3, 0, 0], color=INK, alpha=.12, lw=0)
a.plot([4, 4 - 3 * .6], [3, 0], "-", color=BLUE, lw=2)
a.plot([4, 4 - 3 * 1.3], [3, 0], "--", color=RED, lw=2)
a.text(2.2, -.42, "C = 0.6", color=BLUE, ha="center", fontsize=10)
a.text(.1, -.42, "C = 1.3", color=RED, ha="center", fontsize=10)
a.set(xlim=(-.5, 4.6), ylim=(-.7, 3.3), xlabel="grid point (wind to the right)", ylabel="time step",
      xticks=[], yticks=[0, 1, 2, 3], title="Domain of dependence")
x = np.arange(41)
u0 = np.where((x >= 4) & (x <= 12), np.sin(np.pi * (x - 4) / 8) ** 2, 0.)
for C, st, col, lab in ((.5, "s-", BLUE, "C = 0.5"), (1., "-", INK, "C = 1, exact"),
                        (1.25, "o--", RED, "C = 1.25")):
    u = u0.copy()
    for _ in range(round(10 / C)):
        u[1:] = u[1:] - C * (u[1:] - u[:-1])
    print(C, u.max(), u.min())
    b.plot(x[9:27], u[9:27], st, color=col, ms=4, lw=1.4, label=lab)
b.set(xlabel="grid point", ylabel="value", xticks=[10, 18, 26], title="A bump carried 10 cells")
b.legend(fontsize=9, frameon=False, loc="upper left")
b.set_ylim(-.6, 1.9)
b.set_yticks([0, 1])
fig.tight_layout()
save(fig)
