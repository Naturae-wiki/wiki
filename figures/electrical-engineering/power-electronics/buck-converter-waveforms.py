"""Buck converter: circuit, and inductor voltage and current for heavy, critical and light load."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from naturae import plt, np, INK, RED, BLUE, save

Vin, Vo, L, T = 12, 5, 10e-6, 2e-6
D = Vo / Vin
dI = Vo * (1 - D) * T / L

fig, (a, b, c) = plt.subplots(3, 1, figsize=(6.6, 8), height_ratios=[1.1, 0.9, 1.5])


def wire(*p):
    a.plot(*zip(*p), color=INK, lw=1.4)


wire((0, 1.2), (0, 2.4), (1.2, 2.4))
wire((1.2, 2.4), (1.85, 2.75))
wire((1.9, 2.4), (3.6, 2.4))
th = np.linspace(0, 4 * np.pi, 60)
a.plot(3.6 + th / (4 * np.pi) * 1.4, 2.4 + 0.2 * abs(np.sin(th)), color=INK, lw=1.4)
wire((5, 2.4), (8, 2.4), (8, 1.75))
wire((8, 0.65), (8, 0), (0, 0), (0, 1.02))
wire((-0.3, 1.2), (0.3, 1.2))
wire((-0.16, 1.02), (0.16, 1.02))
wire((2.8, 0), (2.8, 1.05))
a.fill([2.6, 3.0, 2.8], [1.05, 1.05, 1.4], color=INK)
wire((2.6, 1.4), (3.0, 1.4))
wire((2.8, 1.4), (2.8, 2.4))
wire((6.2, 2.4), (6.2, 1.3))
wire((6.2, 1.1), (6.2, 0))
wire((5.9, 1.3), (6.5, 1.3))
wire((5.9, 1.1), (6.5, 1.1))
a.add_patch(plt.Rectangle((7.8, 0.65), 0.4, 1.1, fill=False, ec=INK, lw=1.4))
a.plot([2.8, 2.8, 6.2, 6.2], [2.4, 0, 2.4, 0], "o", color=INK, ms=3.5)
a.text(-0.45, 1.1, "$V_{in}$", ha="right", va="center")
a.text(1.5, 2.95, "S", ha="center")
a.text(3.15, 1.2, "D", va="center")
a.text(4.3, 2.8, "$L$", ha="center")
a.text(5.75, 1.2, "$C$", ha="right", va="center")
a.text(8.35, 1.2, "$V_o$", va="center")
a.annotate("", (5.6, 2.62), (5.1, 2.62), arrowprops=dict(arrowstyle="-|>", color=RED))
a.text(5.35, 2.78, "$i_L$", color=RED, ha="center")
a.set_xlim(-1.4, 9.2)
a.set_ylim(-0.2, 3.3)
a.set_aspect("equal")
a.axis("off")

t = [0, 0, D, D, 1, 1, 1 + D, 1 + D, 2]
v = [0, Vin - Vo, Vin - Vo, -Vo, -Vo, Vin - Vo, Vin - Vo, -Vo, -Vo]
b.plot(t, v, color=INK, lw=1.8)
b.fill_between([0, D], [Vin - Vo] * 2, color=BLUE, alpha=0.25, lw=0)
b.fill_between([D, 1], [-Vo] * 2, color=RED, alpha=0.25, lw=0)
b.axhline(0, color=INK, lw=0.8)
b.text(D / 2, 3.5, "+", ha="center", va="center")
b.text((1 + D) / 2, -2.5, "−", ha="center", va="center")
b.set_ylabel("$v_L$ (V)")
b.set_yticks([-5, 0, 7])
b.set_ylim(-6.5, 8.5)

for I, col, ls, name in ((1, BLUE, "-", "1 A load: continuous"), (dI / 2, INK, "--", "0.29 A load: boundary")):
    c.plot([0, D, 1, 1 + D, 2], I + dI / 2 * np.array([-1, 1, -1, 1, -1]), ls, color=col, lw=2)
    c.text(1.03 if I == 1 else 1.42, I + (0.37 if I == 1 else 0.33), name, color=col)
# light load, duty cycle reduced so that the output stays at 5 V
I = 0.1
d = np.sqrt(2 * L * I / T / Vin * D / (1 - D))
pk = (Vin - Vo) * d * T / L
e = d * Vin / Vo
c.plot([0, d, e, 1, 1 + d, 1 + e, 2], [0, pk, 0, 0, pk, 0, 0], color=RED, lw=2)
c.annotate("0.1 A load:\ndiscontinuous", (0.6, 0.0), (0.72, 0.62), color=RED, ha="center",
           arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
c.set_ylabel("$i_L$ (A)")
c.set_xlabel("time / switching period")
c.set_ylim(-0.05, 1.6)
for ax in (b, c):
    ax.set_xlim(0, 2)
fig.tight_layout()
save(fig)
