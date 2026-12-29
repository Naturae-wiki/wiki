"""Five bridge types with the parts in tension and compression."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, axes = plt.subplots(5, 1, figsize=(6.4, 7.8), height_ratios=[.55, .7, 1, 1, 1])
Cc = dict(color=RED, lw=3.2, solid_capstyle="round")
Tt = dict(color=BLUE, lw=1.6, ls=(0, (4, 1.5)))
G = dict(color=INK, lw=1.2)
names = ["beam", "truss", "arch", "cable-stayed", "suspension"]
for ax, nm, y in zip(axes, names, (.4, .5, .6, 1.15, 1.15)):
    bare(ax)
    ax.set_xlim(-6.6, 6.2)
    ax.text(-6.6, y, nm, fontsize=11, va="bottom")
a = axes[0]
a.plot([-3, 3], [.35, .35], **Cc); a.plot([-3, 3], [0, 0], **Tt)
a.plot([-3, -3], [0, .35], **G); a.plot([3, 3], [0, .35], **G)
a.plot([-3, 3], [-.16, -.16], "^", color=INK, ms=7); a.set_ylim(-.3, .9)
a = axes[1]
xs = np.linspace(-3, 3, 7)
a.plot([-2, 2], [.8, .8], **Cc); a.plot([-3, 3], [0, 0], **Tt)
a.plot([-3, -2], [0, .8], **Cc); a.plot([3, 2], [0, .8], **Cc)
for x in (-2, -1, 1, 2):
    a.plot([x, x - np.sign(x)], [.8, 0], **Tt)
for x in (-1, 1):
    a.plot([x, x], [0, .8], **Cc)
for x in (-2, 2):
    a.plot([x, x], [0, .8], **Tt)
a.plot([-3, 3], [-.16, -.16], "^", color=INK, ms=7); a.set_ylim(-.3, 1.15)
a = axes[2]
x = np.linspace(-3, 3, 25)
f = lambda x: 1.2 * (1 - x**2 / 9)
a.plot(x, f(x), **Cc); a.plot([-3.8, 3.8], [1.3, 1.3], **G)
for q in np.arange(-2.5, 2.6, .5):
    a.plot([q, q], [f(q), 1.3], color=RED, lw=1.2)
for s in (-1, 1):
    a.plot([s * 3, s * 3.8, s * 3.8], [-.1, -.1, 1.3], **G)
    arrow(a, (s * 3.95, -.45), (-s * .87, .4), INK, lw=1.4)
a.set_ylim(-.55, 1.5)
a = axes[3]
H = 1.2
for s in (-1, 1):
    a.plot([s * 3, s * 3], [-.5, H], **Cc)
    for q in (.6, 1.2, 1.8, 2.4, 3.0):
        for u in (-1, 1):
            a.plot([s * 3, s * 3 + u * q * .97], [H - .05 * (3 - q), 0], color=BLUE, lw=1.1, ls=(0, (4, 1.5)))
a.plot([-5.9, 5.9], [0, 0], **Cc); a.plot([-5.9, 5.9], [-.2, -.2], "^", color=INK, ms=7); a.set_ylim(-.55, 1.4)
a = axes[4]
g = lambda x: .15 + (1.2 - .15) * x**2 / 9
a.plot(x, g(x), **Tt)
for s in (-1, 1):
    a.plot([s * 3, s * 3], [-.5, H], **Cc); a.plot([s * 3, s * 5.7], [H, 0], **Tt)
    a.plot([s * 5.45, s * 6.05, s * 6.05, s * 5.45, s * 5.45], [-.4, -.4, 0, 0, -.4], **G)
for q in np.arange(-2.5, 2.6, .5):
    a.plot([q, q], [0, g(q)], color=BLUE, lw=1)
a.plot([-5.45, 5.45], [0, 0], **G); a.set_ylim(-.55, 1.4)
fig.subplots_adjust(hspace=.05)
save(fig)
