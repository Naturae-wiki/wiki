"""Left: sketches of a fall, a rotational slide, a planar slide and a flow. Right: factor of safety of the worked example."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig = plt.figure(figsize=(9.2, 4.3))
gs = fig.add_gridspec(2, 4, width_ratios=[1, 1, 0.12, 1.75], wspace=0.12, hspace=0.25,
                      left=0.02, right=0.98, top=0.93, bottom=0.13)
GROUND, MASS = "#d8d2c4", "#b9886f"


def panel(i, j, title, ground, mass):
    ax = fig.add_subplot(gs[i, j])
    ax.fill(*zip(*ground), color=GROUND, lw=0)
    for m in mass:
        ax.fill(*zip(*m), facecolor=MASS, edgecolor=INK, lw=1)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7.6)
    ax.set_title(title, fontsize=11)
    bare(ax)
    return ax


ax = panel(0, 0, "fall", [(0, 0), (0, 6.5), (3.6, 6.5), (4, 1), (10, .6), (10, 0)],
           [[(4.7, 4.1), (5.4, 4.5), (5.9, 3.9), (5.2, 3.4)],
            [(4, 1), (4, 2.4), (7.2, .8)]])
arrow(ax, (5.3, 3.2), (0, -1.3), RED, 1.6)

# rotational slide: arc of a circle
c, R = np.array([7.2, 7.6]), 5.6
def arc(a, b, n=14):
    t = np.radians(np.linspace(a, b, n))
    return [(c[0] + R * np.cos(k), c[1] + R * np.sin(k)) for k in t]
a = arc(192, 262)
ax = panel(0, 1, "rotational slide (slump)", [(0, 0), (0, 6.5), a[0], *a, (10, 1.6), (10, 0)],
           [[*[q for q in a if q[1] < 4.7], (8.6, 1.95), (8.4, 2.7), (6.6, 3.3), (4.6, 4.8)]])
arrow(ax, (3.2, 3.9), (1.5, -1.6), RED, 1.6)

s = np.tan(np.radians(28))
line = lambda x, d: (x, 6.6 - s * x - d)
ax = panel(1, 0, "planar slide", [(0, 0), line(0, 0), line(1.5, 0), line(1.5, 1), line(7.4, 1), (7.4, .5), (10, .5), (10, 0)],
           [[line(2.3, 1), line(2.3, 0), line(8.1, 0), line(8.1, 1)]])
arrow(ax, (3.6, 6.0), (2.4, -2.4 * s), RED, 1.6)

x = np.linspace(0, 10, 16)
g = 6.4 * np.exp(-x / 3.8) + .3
top = g + 1.1 * np.exp(-((x - 7.0) / 1.7) ** 2) + .35 * ((x > 1.5) & (x < 9.4))
k = (x > 1.2) & (x < 9.5)
ax = panel(1, 1, "flow", [(0, 0), *zip(x, g), (10, 0)], [[*zip(x[k], g[k]), *zip(x[k][::-1], top[k][::-1])]])
arrow(ax, (3.2, 4.5), (1.9, -1.7), RED, 1.6)

ax = fig.add_subplot(gs[:, 3])
b, p, z, gam, gw = np.radians(32), np.radians(35), 1.5, 19.0, 9.81
F = lambda co, m: (co + (gam - m * gw) * z * np.cos(b) ** 2 * np.tan(p)) / (gam * z * np.sin(b) * np.cos(b))
m = np.array([0, 1.0])
ax.plot(m, F(5, m), color=BLUE, lw=2)
ax.plot(m, F(0, m), color=RED, lw=2, ls="--")
ax.axhline(1, color=INK, lw=1)
ax.fill_between(m, 0.4, 1, color=INK, alpha=0.07, lw=0)
for co, col in ((5, BLUE), (0, RED)):
    mc = (co + gam * z * np.cos(b) ** 2 * np.tan(p) - gam * z * np.sin(b) * np.cos(b)) / (gw * z * np.cos(b) ** 2 * np.tan(p))
    ax.plot(mc, 1, "o", color=col)
    ax.annotate(f"$m$ = {mc:.2f}", (mc, 1), (mc - .02, 1.04) if co == 0 else (mc - .17, .92), fontsize=10)
ax.text(.40, 1.36, "with roots, 5 kPa", color=BLUE, fontsize=11)
ax.text(.42, .66, "no cohesion", color=RED, fontsize=11, ha="right")
ax.text(.03, .45, "fails", fontsize=11)
ax.set_xlim(0, 1)
ax.set_ylim(.4, 1.6)
ax.set_xticks([0, .5, 1])
ax.set_yticks([.5, 1, 1.5])
ax.set_xlabel("saturated fraction $m$ of the soil layer")
ax.set_ylabel("factor of safety $F$")
save(fig)
