"""One circuit prepared for nodal analysis (node voltages) and mesh analysis (mesh currents)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save


def line(ax, *pts):
    ax.plot(*zip(*pts), color=INK, lw=1.5, solid_capstyle="round")


def resistor(ax, a, b, label, off):
    a, b = np.array(a, float), np.array(b, float)
    u = (b - a) / np.hypot(*(b - a))
    n = np.array([-u[1], u[0]])
    m, h, w = (a + b) / 2, 0.45, 0.17
    line(ax, a, m - h * u)
    line(ax, m + h * u, b)
    line(ax, *[m + p * h * u + q * w * n for p, q in [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)]])
    ax.text(*(m + off), label, ha="center", va="center", fontsize=11)


def circle(ax, x, y):
    ax.add_patch(plt.Circle((x, y), 0.36, fc="none", ec=INK, lw=1.5))


def circuit(ax):
    resistor(ax, (0, 2.4), (2.2, 2.4), "$R_1$ = 2 kΩ", np.array([0, 0.42]))
    resistor(ax, (2.2, 2.4), (4.4, 2.4), "$R_3$ = 1 kΩ", np.array([0, 0.42]))
    resistor(ax, (2.2, 2.4), (2.2, 0), "$R_2$\n4 kΩ", np.array([0.52, 0]))
    resistor(ax, (4.4, 2.4), (4.4, 0), "$R_4$\n3 kΩ", np.array([0.52, 0]))
    circle(ax, 0, 1.2)
    line(ax, (0, 0), (0, 0.84))
    line(ax, (0, 1.56), (0, 2.4))
    ax.text(0, 1.36, "+", ha="center", va="center", fontsize=11)
    ax.text(0, 1.03, "−", ha="center", va="center", fontsize=11)
    ax.text(-0.5, 1.2, "$V_s$\n12 V", ha="right", va="center", fontsize=11)
    circle(ax, 6.4, 1.2)
    line(ax, (4.4, 2.4), (6.4, 2.4), (6.4, 1.56))
    line(ax, (6.4, 0.84), (6.4, 0), (0, 0))
    arrow(ax, (6.4, 0.95), (0, 0.5), lw=1.5)
    ax.text(6.88, 1.2, "$I_s$\n2 mA", ha="left", va="center", fontsize=11)
    ax.plot([2.2, 4.4], [0, 0], "o", color=INK, ms=4)
    bare(ax)
    ax.set_xlim(-1.75, 7.8)


fig, (a, b) = plt.subplots(2, 1, figsize=(6.2, 6.6))
circuit(a)
circuit(b)
a.plot([0, 2.2, 4.4], [2.4] * 3, "o", color=RED, ms=7)
a.text(-0.2, 2.45, "known: 12 V", color=RED, ha="right", va="center", fontsize=11)
a.text(2.2, 2.65, "$v_1$", color=RED, ha="center", va="bottom", fontsize=14)
a.text(4.4, 2.65, "$v_2$", color=RED, ha="center", va="bottom", fontsize=14)
for k, w in enumerate((0.3, 0.19, 0.08)):
    a.plot([3.3 - w, 3.3 + w], [-0.25 - 0.1 * k] * 2, color=RED, lw=1.8)
a.plot([3.3, 3.3], [0, -0.25], color=RED, lw=1.8)
a.text(3.75, -0.36, "reference, 0 V", color=RED, ha="left", va="center", fontsize=11)
a.set_ylim(-0.6, 3.15)
b.plot([2.2, 4.4], [2.4] * 2, "o", color=INK, ms=4)
t = np.radians(np.linspace(215, -70, 16))
for x, name in ((1.05, "$i_1$"), (3.62, "$i_2$"), (5.63, "$i_3$")):
    r = 0.34
    b.plot(x + r * np.cos(t), 1.2 + r * np.sin(t), color=BLUE, lw=1.8)
    arrow(b, (x + r * np.cos(t[-3]), 1.2 + r * np.sin(t[-3])), (-0.16, -0.05), color=BLUE, lw=1.8)
    b.text(x, 1.2, name, color=BLUE, ha="center", va="center", fontsize=14)
b.set_ylim(-0.3, 3.15)
a.set_title("Nodal analysis", fontsize=12)
b.set_title("Mesh analysis", fontsize=12)
fig.tight_layout()
save(fig)
