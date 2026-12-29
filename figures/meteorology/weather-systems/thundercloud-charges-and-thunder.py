"""Left: sketch of the charge tripole. Right: first and last arrival of thunder from a vertical 5 km channel."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9, 4.6), gridspec_kw=dict(width_ratios=[1.15, 1]))
ax.fill([2.2, 2.6, 2.4, .4, .2, 8.6, 9.8, 9.4, 7.0, 7.3, 7.0], [1.5, 5, 9.2, 10.4, 11.4, 12, 11.4, 10.3, 9.2, 5, 1.5],
        color=INK, alpha=.13, lw=0)
def signs(x0, x1, y0, y1, n, s, c):
    i = np.arange(n)
    ax.plot(x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (i % 2), ls="", marker=s, color=c, ms=9, mew=2.2)
signs(1.9, 8.4, 10.1, 10.9, 10, "+", RED)
signs(2.7, 7.1, 5.6, 6.6, 8, "_", BLUE)
signs(2.9, 4.8, 2.0, 2.6, 3, "+", RED)
ax.plot([5.6, 5.3, 5.7, 5.4, 5.8, 5.5], [6.2, 5, 3.9, 2.6, 1.3, 0], color=OCHRE, lw=2.5)
ax.text(6.0, .6, "cloud to ground", fontsize=9)
ax.plot([4.0, 4.3, 3.9, 4.3], [6.9, 7.8, 8.7, 9.6], color=OCHRE, lw=2.5)
ax.text(4.6, 8.1, "intracloud", fontsize=9)
signs(2, 9, -.45, -.45, 7, "+", RED)
ax.axhline(0, color=INK, lw=1.2)
ax.set(xlim=(0, 10), ylim=(-.9, 12.5), ylabel="height (km)", yticks=[0, 3, 6, 9, 12], xticks=[])
D = np.linspace(0, 12, 25)
t1, t2 = D / .343, np.hypot(D, 5) / .343
bx.fill_between(D, t1, t2, color=INK, alpha=.13, lw=0)
bx.plot(D, t1, color=BLUE, label="from the foot")
bx.plot(D, t2, color=RED, ls="--", label="from the top, 5 km")
bx.text(.7, 8, "rumble", rotation=0)
bx.set(xlabel="distance to the strike point (km)", ylabel="delay after the flash (s)", xlim=(0, 12), ylim=(0, 45),
       xticks=[0, 3, 6, 9, 12], yticks=[0, 10, 20, 30, 40])
bx.legend(loc="upper left", fontsize=9, frameon=False)
fig.tight_layout()
save(fig)
