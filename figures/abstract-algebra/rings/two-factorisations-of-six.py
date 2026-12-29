import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

s = 5**.5
fig, ax = plt.subplots(figsize=(6.2, 4.6))
pts = [(a, b*s) for a in range(-3, 5) for b in (-1, 0, 1)]
ax.plot(*zip(*pts), "o", color=INK, ms=4)
t = np.linspace(0, 2*np.pi, 121)
for n in (2, 3):
    ax.plot(n**.5*np.cos(t), n**.5*np.sin(t), "--", color=OCHRE, lw=1.2)
ax.plot([2, 3], [0, 0], "s", color=BLUE, ms=9)
ax.plot([1, 1], [s, -s], "D", color=RED, ms=9)
ax.text(2.1, .22, "2", color=BLUE); ax.text(3.1, .22, "3", color=BLUE)
ax.text(1.18, s+.2, r"$1+\sqrt{-5}$", color=RED)
ax.text(1.18, -s-.5, r"$1-\sqrt{-5}$", color=RED)
ax.text(-.08, .2, "0", ha="right")
ax.text(0, .98, r"$N=2$", color=OCHRE, ha="center", va="center", fontsize=9)
ax.text(0, 1.93, r"$N=3$", color=OCHRE, ha="center", va="center", fontsize=9)
ax.set_xlim(-3.4, 4.4); ax.set_ylim(-3, 3)
bare(ax)
save(fig)
