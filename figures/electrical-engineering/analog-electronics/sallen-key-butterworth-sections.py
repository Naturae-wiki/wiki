import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

# Left: unity-gain Sallen-Key low-pass section. Right: fourth-order design at 1 kHz.
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.1), gridspec_kw=dict(width_ratios=[1, 1.05]))


W = []  # all wires, joined into one path with gaps


def wire(*p):
    W.extend([*p, (np.nan, np.nan)])


def res(x, y, t):
    a.add_patch(plt.Rectangle((x, y - .16), 1, .32, fill=False, ec=INK, lw=1.5))
    a.text(x + .5, y + .3, t, ha="center", fontsize=12)


wire((0, 2), (.6, 2)); res(.6, 2, "$R$"); wire((1.6, 2), (2.8, 2)); res(2.8, 2, "$R$")
wire((3.8, 2), (5.2, 2))
a.add_patch(plt.Polygon([(5.2, .9), (5.2, 2.5), (6.7, 1.7)], fill=False, ec=INK, lw=1.5))
a.text(5.3, 2, "+", va="center", fontsize=12); a.text(5.3, 1.3, "−", va="center", fontsize=12)
wire((6.7, 1.7), (7.8, 1.7))
wire((5.2, 1.3), (4.9, 1.3), (4.9, .3), (7.1, .3), (7.1, 1.7))
wire((2.2, 2), (2.2, 3.4), (4.5, 3.4)); wire((4.7, 3.4), (7.1, 3.4), (7.1, 1.7))
wire((4.5, 3.1), (4.5, 3.7)); wire((4.7, 3.1), (4.7, 3.7)); a.text(4.6, 3.85, "$C_1$", ha="center", fontsize=12)
wire((4.3, 2), (4.3, 1.1)); wire((4, 1.1), (4.6, 1.1)); wire((4, .9), (4.6, .9)); wire((4.3, .9), (4.3, .1))
wire((4, .1), (4.6, .1)); wire((4.1, 0), (4.5, 0)); wire((4.2, -.1), (4.4, -.1))
a.text(3.85, 1, "$C_2$", ha="right", va="center", fontsize=12)
a.plot(*zip(*W), color=INK, lw=1.5)
a.plot([2.2, 4.3, 7.1], [2, 2, 1.7], "o", color=INK, ms=5)
a.text(2.05, 2.2, "$V_x$", ha="right", fontsize=12); a.text(4.35, 2.2, "$V_+$", fontsize=12)
a.text(0, 2.2, "$V_\\mathrm{in}$", ha="center", fontsize=12); a.text(7.85, 1.7, "$V_\\mathrm{out}$", va="center", fontsize=12)
a.set(xlim=(-.4, 8.8), ylim=(-.4, 4.4)); a.set_aspect("equal"); a.axis("off")

f = np.logspace(2, 4, 41)
s = 2j * np.pi * f


def sec(R, C1, C2):
    return 1 / (1 + 2 * R * C2 * s + R * R * C1 * C2 * s * s)


h1, h2 = sec(14.5e3, 12e-9, 10e-9), sec(12.7e3, 33e-9, 4.7e-9)
db = lambda h: 20 * np.log10(abs(h))
b.semilogx(f, db(h1), "--", color=BLUE, label="section 1, $Q=0.55$")
b.semilogx(f, db(h2), "-.", color=RED, label="section 2, $Q=1.32$")
b.semilogx(f, db(h1 * h2), color=INK, lw=2.4, label="cascade")
b.set(xlabel="frequency (Hz)", ylabel="gain (dB)", yticks=[-60, -40, -20, 0], ylim=(-60, 8), xlim=(100, 1e4))
b.minorticks_off(); b.axvline(1000, color=INK, lw=.8, ls=":"); b.legend(loc="lower left", fontsize=10)
fig.tight_layout(); save(fig)
