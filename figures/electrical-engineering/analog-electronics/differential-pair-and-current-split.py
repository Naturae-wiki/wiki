"""Differential pair biased by a current mirror, and the split of the tail current against the differential input."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.5, 4.8), layout="constrained", gridspec_kw=dict(width_ratios=[1.15, 1]))
seg = []
w = lambda *p: seg.extend([*p, (np.nan, np.nan)])


def npn(x, y, d):                # base bar at (x, y); collector and emitter on side d
    ax.plot([x, x], [y - 0.33, y + 0.33], color=INK, lw=3)
    w((x, y + 0.15), (x + 0.4 * d, y + 0.45), (x + 0.4 * d, y + 0.6)); w((x + 0.4 * d, y - 0.45), (x + 0.4 * d, y - 0.6))
    ax.annotate("", xy=(x + 0.4 * d, y - 0.45), xytext=(x, y - 0.15), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, shrinkA=0, shrinkB=0))


def res(x, y0, y1, s, side=1):
    a, b = (y0 + y1) / 2 - 0.4, (y0 + y1) / 2 + 0.4
    w((x, y0), (x, a)); w((x, b), (x, y1)); w((x - 0.13, a), (x + 0.13, a), (x + 0.13, b), (x - 0.13, b), (x - 0.13, a))
    ax.text(x + 0.22 * side, (a + b) / 2, s, va="center", ha="left" if side > 0 else "right", fontsize=11)


npn(1, 3.1, 1); npn(4, 3.1, -1); npn(2.9, 1.2, -1); npn(4.6, 1.2, 1)
w((0.5, 3.1), (1, 3.1)); w((4, 3.1), (4.4, 3.1))
w((1.4, 2.5), (1.4, 2.25), (3.6, 2.25), (3.6, 2.5)); w((2.5, 2.25), (2.5, 1.8))
w((2.9, 1.2), (4.6, 1.2)); w((4.0, 1.2), (4.0, 1.9), (5.0, 1.9), (5.0, 1.8))
res(1.4, 3.7, 5.5, "$R_C$", -1); res(3.6, 3.7, 5.5, "$R_C$"); res(5.0, 1.9, 5.5, r"$R_\mathrm{ref}$")
w((1.1, 5.5), (5.3, 5.5)); w((2.2, 0.6), (5.3, 0.6)); w((1.4, 3.95), (2.0, 3.95)); w((3.6, 3.95), (3.0, 3.95))
for x, y in ((2.5, 2.25), (4.0, 1.2), (5.0, 1.9), (1.4, 3.95), (3.6, 3.95)):
    ax.plot(x, y, "o", color=INK, ms=4)
for x, y, s, c, dy in ((0.5, 3.1, "$v_1$", BLUE, 0.28), (4.4, 3.1, "$v_2$", BLUE, 0.28), (2.0, 3.95, "$v_{c1}$", RED, 0.28), (3.0, 3.95, "$v_{c2}$", RED, 0.28)):
    ax.plot(x, y, "o", mfc="white", mec=c, ms=6, mew=1.6, zorder=5); ax.text(x, y + dy, s, color=c, ha="center", fontsize=12)
ax.annotate("", xy=(2.5, 1.85), xytext=(2.5, 2.2), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))
ax.text(2.35, 1.95, r"$I_\mathrm{EE}$", ha="right", va="center", fontsize=12)
for x, y, s in ((1.55, 3.1, "Q1"), (3.45, 3.1, "Q2"), (2.35, 1.2, "Q3"), (5.12, 1.2, "Q4")):
    ax.text(x, y, s, ha="right" if s in ("Q2", "Q3") else "left", va="center", fontsize=10)
ax.text(1.0, 5.5, r"$+V_{CC}$", ha="right", va="center"); ax.text(2.1, 0.6, r"$-V_{EE}$", ha="right", va="center")
ax.plot(*zip(*seg), color=INK, lw=1.4)
ax.set(xlim=(0.1, 6.0), ylim=(0.3, 5.8)); ax.set_aspect("equal"); ax.axis("off")

VT = 25.852
v = np.linspace(-150, 150, 61)
bx.plot(v, 1 / (1 + np.exp(-v / VT)), color=BLUE, lw=2); bx.plot(v, 1 / (1 + np.exp(v / VT)), color=RED, lw=2, ls="--")
t = np.array([-2 * VT, 2 * VT]); bx.plot(t, 0.5 + t / (4 * VT), color=INK, lw=1, ls=":")
bx.text(100, 0.91, "$i_{C1}$", color=BLUE, fontsize=12); bx.text(100, 0.07, "$i_{C2}$", color=RED, fontsize=12)
bx.text(56, 0.985, "tangent", fontsize=10, ha="left", va="bottom")
bx.set(xlabel="$v_1 - v_2$ (mV)", ylabel=r"current / $I_\mathrm{EE}$", xlim=(-150, 150), ylim=(0, 1.06))
bx.set_xticks([-100, -50, 0, 50, 100]); bx.set_yticks([0, 0.25, 0.5, 0.75, 1])
save(fig)
