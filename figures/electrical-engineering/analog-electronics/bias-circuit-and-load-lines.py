"""Voltage-divider bias circuit, and operating points on the load line for three current gains."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

VCC, RC, RE, RTH, VTH, VBE, RB = 12, 4.7, 1.0, 470 / 57, 120 / 57, 0.7, 878.4   # V, kilohm
fig, (c, f, d) = plt.subplots(1, 3, figsize=(10.5, 4.0), layout="constrained",
                              gridspec_kw=dict(width_ratios=[0.85, 1, 1]))


def wire(*pts):
    c.plot(*zip(*pts), color=INK, lw=1.4, solid_capstyle="round")


def resistor(x, y, label, side):
    c.add_patch(plt.Rectangle((x - 0.16, y - 0.45), 0.32, 0.9, fill=False, ec=INK, lw=1.4))
    c.text(x + side * 0.3, y, label, ha="left" if side > 0 else "right", va="center", fontsize=9)


# supply rail and ground rail
wire((0, 6), (2, 6)); wire((0, 0), (2, 0))
c.text(1, 6.12, "+12 V", ha="center", va="bottom", fontsize=9)
wire((1, 0), (1, -0.25)); wire((0.75, -0.25), (1.25, -0.25)); wire((0.85, -0.37), (1.15, -0.37))
# divider
wire((0, 6), (0, 4.95)); wire((0, 4.05), (0, 1.95)); wire((0, 1.05), (0, 0))
resistor(0, 4.5, "$R_1$\n47 k", -1); resistor(0, 1.5, "$R_2$\n10 k", -1)
# transistor: base bar, collector and emitter leads
wire((0, 3), (1.55, 3)); c.plot([1.55, 1.55], [2.6, 3.4], color=INK, lw=3)
c.plot(0, 3, "o", color=INK, ms=4)
wire((1.55, 3.15), (2, 3.55), (2, 4.05)); wire((2, 4.95), (2, 6))
c.annotate("", xy=(2, 2.45), xytext=(1.55, 2.85), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, shrinkA=0, shrinkB=0))
wire((2, 2.45), (2, 1.95)); wire((2, 1.05), (2, 0))
resistor(2, 4.5, "$R_C$\n4.7 k", 1); resistor(2, 1.5, "$R_E$\n1 k", 1)
for x, y, s in ((0.75, 3.12, "B"), (2.12, 3.6, "C"), (2.12, 2.4, "E")):
    c.text(x, y, s, fontsize=9, va="bottom" if s == "B" else "center")
c.set(xlim=(-1.1, 3.1), ylim=(-0.6, 6.7)); c.set_aspect("equal"); c.axis("off")
c.set_title("voltage-divider bias", fontsize=10)

v = np.concatenate([np.linspace(0, 0.8, 22), [12.5]])
for ax, r, title in ((f, RC, "fixed base current"), (d, RC + RE, "voltage-divider bias")):
    load = lambda x: (VCC - x) / r
    ax.plot([0, VCC], [load(0), 0], color=INK, lw=1.6)
    for beta, col, ls, mk in ((100, BLUE, "-", "o"), (200, RED, "--", "s"), (300, INK, ":", "^")):
        ib = (VCC - VBE) / RB if ax is f else (VTH - VBE) / (RTH + (beta + 1) * RE)
        curve = lambda x: beta * ib * np.tanh(x / 0.15)      # schematic knee
        ax.plot(v, curve(v), color=col, ls=ls, lw=1.3)
        g = np.linspace(0, 12, 60001)
        q = g[np.argmin(abs(curve(g) - load(g)))]
        ax.plot(q, load(q), mk, color=col, ms=7, label=rf"$\beta$ = {beta}", zorder=5, clip_on=False)
    ax.set(xlabel="$V_{CE}$ (V)", ylabel="$I_C$ (mA)", xlim=(0, 12.5), ylim=(0, 4.3),
           xticks=[0, 4, 8, 12], yticks=[0, 1, 2, 3, 4])
    ax.set_title(title, fontsize=10)
    ax.text(8.4, load(8.4) + 0.12, "load line", fontsize=9)
d.legend(loc="upper right", frameon=False, fontsize=9)
save(fig)
