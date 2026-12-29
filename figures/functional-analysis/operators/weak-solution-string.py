import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

x = np.linspace(0, 1, 121)
u = np.where(x <= .5, 3*x/8 - x**2/2, (1 - x)/8)
K = 4*np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 2.]])
c = np.linalg.solve(K, [1/4, 1/8, 0])
fig, ax = plt.subplots(figsize=(6, 3.4))
ax.axvspan(0, .5, color=OCHRE, alpha=.15, lw=0)
ax.plot(x, u, color=BLUE, lw=2)
ax.plot([0, .25, .5, .75, 1], [0, *c, 0], "o--", color=RED, lw=1.2, ms=5)
ax.text(.2, .006, "$f=1$", color=INK)
ax.text(.6, .006, "$f=0$", color=INK)
ax.text(.4, .073, "$u$", color=BLUE)
ax.set_xlim(0, 1); ax.set_ylim(0, .082)
ax.set_xlabel("$x$"); ax.set_ylabel("$u(x)$")
save(fig)
