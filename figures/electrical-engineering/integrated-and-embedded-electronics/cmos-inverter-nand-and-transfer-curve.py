import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

# Left: inverter. Centre: two-input NAND. Right: static transfer curve and current (square law).
fig, (a, n, b) = plt.subplots(1, 3, figsize=(11, 4.2), gridspec_kw=dict(width_ratios=[.8, 1.2, 1.7]))


W = {}  # wires of each panel, joined into one path with gaps


def wire(ax, *p):
    W.setdefault(ax, []).extend([*p, (np.nan, np.nan)])


def mos(ax, x, y, p, g, lead=.75):
    """Transistor with vertical channel at x, centred on y, gate on the left."""
    wire(ax, (x, y + .6), (x, y + .3), (x - .25, y + .3), (x - .25, y - .3), (x, y - .3), (x, y - .6))
    wire(ax, (x - .38, y + .3), (x - .38, y - .3))
    e = x - .38
    if p:
        ax.add_patch(plt.Circle((e - .09, y), .09, fill=False, ec=INK, lw=1.4)); e -= .18
    wire(ax, (e, y), (x - lead, y))
    if g:
        ax.text(x - lead - .08, y, g, ha="right", va="center", fontsize=12)


def rails(ax, x, top, xs):
    wire(ax, (xs[0], top), (xs[1], top)); ax.text(sum(xs) / 2, top + .12, "$V_{DD}$", ha="center", fontsize=12)
    for i, w in enumerate((.3, .2, .1)):
        wire(ax, (x - w, -.1 * i), (x + w, -.1 * i))


mos(a, 1.5, 3.4, True, ""); mos(a, 1.5, 1.4, False, "")
wire(a, (1.5, 2), (1.5, 2.8)); wire(a, (1.5, 0), (1.5, .8)); wire(a, (.75, 1.4), (.75, 3.4))
wire(a, (.35, 2.4), (.75, 2.4)); wire(a, (1.5, 2.4), (2, 2.4)); rails(a, 1.5, 4, (1.2, 1.8))
a.plot([.75, 1.5], [2.4, 2.4], "o", color=INK, ms=4)
a.text(.3, 2.4, "$V_\\mathrm{in}$", ha="right", va="center", fontsize=12); a.text(2.05, 2.4, "$V_\\mathrm{out}$", va="center", fontsize=12)
a.text(1.65, 3.4, "p", va="center"); a.text(1.65, 1.4, "n", va="center")
a.text(1.4, -.75, "inverter", ha="center")
mos(n, 1.2, 3.4, True, "A"); mos(n, 2.8, 3.4, True, "B"); wire(n, (1.2, 4), (2.8, 4))
wire(n, (1.2, 2.8), (1.2, 2.6), (2.8, 2.6), (2.8, 2.8)); wire(n, (2, 2.6), (2, 2.4)); wire(n, (2.8, 2.6), (3.2, 2.6))
mos(n, 2, 1.8, False, "A"); mos(n, 2, .6, False, "B"); rails(n, 2, 4, (1.7, 2.3))
n.plot([2, 2.8], [2.6, 2.6], "o", color=INK, ms=4); n.text(3.27, 2.6, "out", va="center"); n.text(2, -.75, "NAND", ha="center")
for ax, x in ((a, (-.35, 2.8)), (n, (0, 3.9))):
    ax.plot(*zip(*W[ax]), color=INK, lw=1.5)
    ax.set(xlim=x, ylim=(-1, 4.5)); ax.set_aspect("equal"); ax.axis("off")

V, T, k = 1.8, .45, 600.


def idn(vg, vd):
    o = np.maximum(vg - T, 0)
    return np.where(vd < o, k * (o * vd - vd**2 / 2), k * o * o / 2)


def solve(vi):
    lo, hi = 0., V
    for _ in range(50):
        m = (lo + hi) / 2
        if idn(vi, m) > idn(V - vi, V - m): hi = m
        else: lo = m
    return (lo + hi) / 2


g = V / 2 - .9 * np.linspace(1, .001, 26)**2  # denser near the switching point
x = np.r_[g[:-1], .8999, .9001, V - g[-2::-1]]
y = np.array([solve(v) for v in x])
b.plot(x, y, color=INK, lw=2.4); b.plot([0, V], [0, V], ":", color=INK, lw=1)
for v, t in ((.7875, "$V_{IL}$"), (1.0125, "$V_{IH}$")):
    b.plot([v, v], [0, 1.8], "--", color=BLUE, lw=1.1); b.plot(v, solve(v), "o", color=BLUE, ms=5)
b.text(.76, 1.82, "$V_{IL}$", ha="right", color=BLUE, fontsize=12); b.text(1.03, 1.82, "$V_{IH}$", color=BLUE, fontsize=12)

b.set(xlabel="input (V)", ylabel="output (V)", xticks=[0, .9, 1.8], yticks=[0, .9, 1.8], xlim=(0, V), ylim=(0, 1.95))
c = b.twinx(); c.plot(x, idn(x, y), "-.", color=RED, lw=1.6)
c.set(ylim=(0, 195), ylabel="current (µA)"); c.set_yticks([0, 30, 60])
fig.tight_layout(); save(fig)
