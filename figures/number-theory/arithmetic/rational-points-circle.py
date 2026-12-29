import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.4, 4.2))
a = np.linspace(0, 2*np.pi, 181)
ax.plot(np.cos(a), np.sin(a), color=INK, lw=1.3)
ax.plot([-1.25, 1.25], [0, 0], color=INK, lw=.6)
ax.plot([0, 0], [-1.15, 1.2], color=INK, lw=.6)
for m, n, c, dy in [(2, 1, RED, .03), (3, 2, BLUE, .12), (4, 1, GREEN, .03)]:
    x, y, z = m*m - n*n, 2*m*n, m*m + n*n
    X, Y = x/z, y/z
    ax.plot([-1, X], [0, Y], color=c, lw=1.4)
    ax.plot(X, Y, "o", color=c, ms=6)
    ax.text(X + .07, Y + dy, rf"$({x}/{z},\,{y}/{z})$,  $t={n}/{m}$", color=c, va="center")
ax.plot(-1, 0, "o", color=INK, ms=6)
ax.text(-1.07, .1, r"$(-1,0)$", ha="right")
ax.set_xlim(-1.6, 2.5); ax.set_ylim(-1.2, 1.25)
bare(ax)
save(fig)
