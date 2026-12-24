"""Series RLC circuit in the s domain and the transient obtained by inverting its transforms."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save


def line(ax, *pts):
    ax.plot(*zip(*pts), color=INK, lw=1.5, solid_capstyle="round")


def box(ax, x, y, label, vertical=False, off=(0, 0.42)):
    w, h = (0.17, 0.42) if vertical else (0.42, 0.17)
    ax.add_patch(plt.Rectangle((x - w, y - h), 2 * w, 2 * h, fc="none", ec=INK, lw=1.5))
    ax.text(x + off[0], y + off[1], label, ha="center", va="center", fontsize=12)


fig, (a, b) = plt.subplots(2, 1, figsize=(6.2, 6.6), height_ratios=[1, 1.15])
Y = 3.0
line(a, (0, 1.86), (0, Y), (0.88, Y))
box(a, 1.3, Y, "$R$")
line(a, (1.72, Y), (2.48, Y))
box(a, 2.9, Y, "$sL$")
line(a, (3.32, Y), (3.94, Y))
line(a, (4.66, Y), (5.8, Y), (5.8, 2.67))
box(a, 5.8, 2.25, r"$\dfrac{1}{sC}$", True, (0.6, 0))
line(a, (5.8, 1.83), (5.8, 1.16))
line(a, (5.8, 0.44), (5.8, 0), (0, 0), (0, 1.14))
for x, y in ((0, 1.5), (4.3, Y), (5.8, 0.8)):
    a.add_patch(plt.Circle((x, y), 0.36, fc="none", ec=INK if x == 0 else RED, lw=1.8))
for x, y, s in ((0, 1.67, "+"), (0, 1.33, "−"), (4.13, Y, "−"), (4.47, Y, "+"), (5.8, 0.97, "+"), (5.8, 0.63, "−")):
    a.text(x, y, s, ha="center", va="center", fontsize=11)
a.text(-0.5, 1.5, "$V_s(s)$", ha="right", va="center", fontsize=12)
a.text(4.3, Y + 0.55, "$L\\,i_0$", color=RED, ha="center", va="center", fontsize=12)
a.text(5.32, 0.8, "$v_0/s$", color=RED, ha="right", va="center", fontsize=12)
arrow(a, (1.85, 2.55), (0.85, 0), color=BLUE)
a.text(2.28, 2.25, "$I(s)$", color=BLUE, ha="center", va="center", fontsize=12)
a.plot([5.8, 5.8], [Y, 0], "o", color=INK, ms=4)
a.plot([6.95] * 2, [0.1, 2.9], color=INK, lw=1)
for y in (0.1, 2.9):
    a.plot([6.87, 7.03], [y, y], color=INK, lw=1)
a.text(7.12, 1.5, "$V_C(s)$", ha="left", va="center", fontsize=12)
bare(a)
a.set_xlim(-1.4, 8.1)
a.set_ylim(-0.2, 3.9)

t = np.linspace(0, 1, 90)
w = 8000e-3 * t
e = np.exp(-6 * t)
vc = 10 - 6 * e * (np.cos(8 * t) + 0.75 * np.sin(8 * t))
i = 75 * e * np.sin(8 * t)
b.axhline(10, color=INK, lw=1, ls=":")
b.plot(t, vc, color=RED)
b.text(0.66, 10.9, "capacitor voltage (V)", color=RED, ha="center", fontsize=11)
b.plot(t, i / 5, color=BLUE, ls="--")
b.text(0.27, 4.8, "current (mA, divided by 5)", color=BLUE, ha="left", fontsize=11)
b.text(0.99, 9.25, "10 V", ha="right", fontsize=11)
b.plot([0], [4], "o", color=RED, ms=5)
b.set_xlim(0, 1)
b.set_ylim(-1, 12)
b.set_xlabel("time (ms)")
b.set_ylabel("value")
fig.tight_layout()
save(fig)
