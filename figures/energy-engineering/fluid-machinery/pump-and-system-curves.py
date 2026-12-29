"""Pump curves at two speeds, system curve and efficiency. Used by content/energy-engineering/fluid-machinery/pumps-and-cavitation.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save  # noqa: E402

Q = np.linspace(0, 18, 22)
k = 5.17 / 144
pump = lambda q, s=1: 33 * s**2 - 0.054 * q**2  # noqa: E731
fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 5.4), sharex=True, height_ratios=[2.4, 1])
a.plot(Q, pump(Q), color=BLUE)
q = Q[Q < 16]
a.plot(q, pump(q, 0.9), color=BLUE, ls="--")
a.plot(Q, 20 + k * Q**2, color=RED)
for s in (1, 0.9):
    q0 = np.sqrt((33 * s**2 - 20) / (0.054 + k))
    a.plot([q0], [20 + k * q0**2], "o", color=INK, ms=7, zorder=5)
    a.plot([q0, q0], [10, 20 + k * q0**2], color=INK, lw=0.8, ls=":")
    a.text(q0 + 0.15, 11, f"{q0:.1f} L/s", fontsize=9)
a.text(3.2, 33.2, "pump, 2900 rpm", color=BLUE, fontsize=9)
a.text(0.3, 24.6, "pump, 2610 rpm", color=BLUE, fontsize=9)
a.text(15.3, 29.4, "system", color=RED, fontsize=9, ha="right")
a.text(0.3, 18.4, "static lift 20 m", color=RED, fontsize=9)
a.set(ylim=(10, 36), ylabel="head $H$ (m)")
b.plot(Q, 72 * (1 - ((Q - 13) / 13) ** 2), color=GREEN)
b.plot([13], [72], "s", color=INK, ms=6)
b.text(13, 60, "best", ha="center", va="top", fontsize=9)
b.set(xlim=(0, 18), ylim=(0, 80), xlabel="flow rate $Q$ (L/s)", ylabel="efficiency (%)")
b.yaxis.label.set_fontsize(9)
save(fig)
