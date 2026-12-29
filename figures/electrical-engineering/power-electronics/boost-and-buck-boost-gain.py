"""Boost and buck-boost circuits, and voltage gain against duty cycle with and without inductor resistance."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from naturae import plt, np, INK, RED, BLUE, GREEN, save

fig = plt.figure(figsize=(6.8, 7.4))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 2.1])


def circuit(ax, boost):
    lines = []

    def wire(*p):
        lines.extend([*p, (np.nan, np.nan)])

    s = np.linspace(0, 1, 22)
    bump = 0.22 * abs(np.sin(3 * np.pi * s))
    wire((0, 1.4), (0, 2.6), (0.8, 2.6))
    wire((-0.35, 1.4), (0.35, 1.4))
    wire((-0.18, 1.2), (0.18, 1.2))
    wire((0, 1.2), (0, 0), (6.6, 0), (6.6, 0.8))
    if boost:
        wire(*zip(0.8 + 1.4 * s, 2.6 + bump))
        wire((2.2, 2.6), (3.7, 2.6))
        wire((3, 2.6), (3, 1.7))
        wire((3, 1.0), (3.4, 1.65))
        wire((3, 1.0), (3, 0))
        ax.fill([3.7, 3.7, 4.1], [2.4, 2.8, 2.6], color=INK)
        wire((4.1, 2.4), (4.1, 2.8))
        ax.text(1.5, 3.0, "$L$", ha="center")
        ax.text(2.75, 1.3, "S", ha="right", va="center")
    else:
        wire((0.8, 2.6), (1.45, 2.95))
        wire((1.5, 2.6), (3.7, 2.6))
        wire((3, 2.6), (3, 2.0))
        wire(*zip(3 + bump, 2.0 - 1.4 * s))
        wire((3, 0.6), (3, 0))
        ax.fill([4.1, 4.1, 3.7], [2.4, 2.8, 2.6], color=INK)
        wire((3.7, 2.4), (3.7, 2.8))
        ax.text(2.8, 1.3, "$L$", ha="right", va="center")
        ax.text(1.1, 3.1, "S", ha="center")
    wire((4.1, 2.6), (6.6, 2.6), (6.6, 1.8))
    wire((5.1, 2.6), (5.1, 1.4))
    wire((4.8, 1.4), (5.4, 1.4))
    wire((4.8, 1.2), (5.4, 1.2))
    wire((5.1, 1.2), (5.1, 0))
    wire((6.4, 0.8), (6.8, 0.8), (6.8, 1.8), (6.4, 1.8), (6.4, 0.8))
    ax.plot(*zip(*lines), color=INK, lw=1.4)
    ax.plot([3, 3, 5.1, 5.1], [2.6, 0, 2.6, 0], "o", color=INK, ms=3)
    ax.text(3.9, 3.0, "D", ha="center")
    ax.text(4.65, 1.3, "$C$", ha="right", va="center")
    ax.text(0.5, 1.3, "$V_{in}$", va="center")
    ax.text(7.0, 1.3, "$R$", va="center")
    ax.text(7.0, 2.3, "+" if boost else "−", va="center")
    ax.text(7.0, 0.3, "−" if boost else "+", va="center")
    ax.set_title("boost" if boost else "buck-boost", fontsize=11)
    ax.set_xlim(-0.6, 7.6)
    ax.set_ylim(-0.2, 3.6)
    ax.set_aspect("equal")
    ax.axis("off")


circuit(fig.add_subplot(gs[0, 0]), True)
circuit(fig.add_subplot(gs[0, 1]), False)

g = fig.add_subplot(gs[1, :])
D = 1 - np.geomspace(1, 0.1, 32)
g.plot(D, 1 / (1 - D), color=INK, lw=1.8)
g.plot(D, D / (1 - D), "--", color=GREEN, lw=1.8)
D = np.r_[np.linspace(0, 0.85, 15), np.linspace(0.855, 1, 28)]
for r, col, ls in ((1 / 240, BLUE, "-."), (0.04, RED, ":")):
    g.plot(D, (1 - D) / ((1 - D)**2 + r), ls, color=col, lw=2.2)
    g.plot(1 - r**0.5, 0.5 / r**0.5, "o", color=col, ms=5)
g.text(0.86, 9.0, "ideal boost", ha="right")
g.text(0.60, 0.72, "ideal buck-boost", color=GREEN, va="center")
g.text(0.925, 8.0, "$R_L/R$ = 1/240", color=BLUE, ha="left")
g.text(0.79, 1.6, "$R_L/R$ = 1/25", color=RED, ha="center")
g.set_xlim(0, 1.12)
g.set_xticks([0, 0.5, 1])
g.set_ylim(0, 10)
g.set_yticks([0, 5, 10])
g.set_xlabel("duty cycle $D$")
g.set_ylabel("gain $|V_o|/V_{in}$")
fig.tight_layout()
save(fig)
