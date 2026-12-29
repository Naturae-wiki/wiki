"""Inverted pendulum with its zero moment point, and three steps of walking."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

h, g, s, T = 0.9, 9.81, 0.5, 0.5
Tc = np.sqrt(h / g)
C, S = np.cosh(T / Tc), np.sinh(T / Tc)
v0 = (s / 2) * (1 + C) / (Tc * S)

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4), width_ratios=[1, 1.35])
p, x = 0.05, 0.25
a.plot([-0.35, 0.6], [0, 0], color=INK, lw=1)
a.plot([-0.05, 0.20], [0.012, 0.012], color=INK, lw=6, solid_capstyle="butt")
a.plot([p, x], [0.02, h], color=INK, lw=1, ls="--")
a.plot(x, h, "o", ms=13, color=INK)
a.text(x - 0.05, h + 0.04, "centre of mass", ha="right")
k = 0.38
arrow(a, (x, h), (0, -k), BLUE)
a.text(x + 0.02, h - k, r"$m\vec g$", color=BLUE, va="top")
arrow(a, (p, 0.02), ((x - p) / h * k, k), RED)
a.text(p + 0.02, 0.44, "ground\nforce", color=RED, ha="right")
arrow(a, (x, h), ((x - p) / h * k * 2, 0), GREEN)
a.text(x + 0.19, h + 0.03, r"$\ddot x$", color=GREEN)
a.plot([p], [0], "v", ms=9, color=RED, zorder=5)
a.text(p, -0.04, "ZMP", ha="center", va="top", color=RED)
a.text(0.23, 0.03, "foot", ha="left")
arrow(a, (0.52, 0.45), (0, 0.45), INK, lw=1)
arrow(a, (0.52, 0.45), (0, -0.45), INK, lw=1)
a.text(0.54, 0.45, "$h$")
a.set(xlim=(-0.35, 0.62), ylim=(-0.12, 1.05))
bare(a)

t = np.linspace(0, T, 14)
for n in range(3):
    X = n * s + (-s / 2) * np.cosh(t / Tc) + Tc * v0 * np.sinh(t / Tc)
    V = (-s / 2) / Tc * np.sinh(t / Tc) + v0 * np.cosh(t / Tc)
    L = lambda q: q if n == 0 else None
    b.plot(n * T + t, X, color=INK, label=L("centre of mass $x$"))
    b.plot(n * T + t, X + Tc * V, color=BLUE, ls="--", label=L(r"capture point $\xi$"))
    b.plot([n * T, n * T + T], [n * s] * 2, color=RED, lw=4, solid_capstyle="butt", label=L("ZMP (foot)"))
b.set(xlabel="time (s)", ylabel="position (m)", xlim=(0, 1.5), ylim=(-0.4, 1.8), xticks=(0, 0.5, 1, 1.5), yticks=(0, 0.5, 1, 1.5))
b.legend(fontsize=9, loc="upper left")
fig.tight_layout()
save(fig)
