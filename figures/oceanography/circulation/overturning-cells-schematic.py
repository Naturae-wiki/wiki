"""Schematic of the two overturning cells in an Atlantic section (thermohaline-circulation)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(8.4, 4.1))
ax.fill([-80, -80, -75, -70, -66], [5.4, 0, 0.5, 3, 5.4], color=INK, alpha=0.25, lw=0)
ax.fill([57, 61, 64, 67, 70, 80, 80], [5.4, 2.5, 0.8, 2.3, 3, 3, 5.4], color=INK, alpha=0.25, lw=0)


def path(x, y, c, ls="-"):
    from scipy.interpolate import PchipInterpolator
    s = np.linspace(0, len(x) - 1, 60)
    i = np.arange(len(x))
    X, Y = PchipInterpolator(i, x)(s), PchipInterpolator(i, y)(s)
    ax.plot(X, Y, color=c, lw=2.6, ls=ls)
    ax.annotate("", xy=(X[-1], Y[-1]), xytext=(X[-3], Y[-3]),
                arrowprops=dict(arrowstyle="-|>", color=c, lw=2.6, shrinkA=0, shrinkB=0, mutation_scale=16))


path([-48, -30, 0, 40, 69], [0.3, 0.6, 0.6, 0.5, 0.3], RED)
path([71, 70, 64, 56, 40, 0, -35, -56], [0.5, 1.2, 0.65, 2.0, 2.5, 2.6, 2.2, 0.35], BLUE)
path([-72, -69, -62, -40, 0, 35], [0.4, 2.4, 4.6, 4.9, 4.8, 4.5], INK)
for x in (-25, 5, 30):
    path([x, x + 1, x], [4.3, 3.8, 3.3], INK, ":")
ax.annotate("", xy=(-42, -0.35), xytext=(-56, -0.35), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2))
ax.text(-60, -0.62, "Ekman transport", color=GREEN, ha="left")
ax.text(5, 1.15, "warm return flow", color=RED, ha="center")
ax.text(5, 2.3, "North Atlantic Deep Water", color=BLUE, ha="center")
ax.text(-12, 5.28, "Antarctic Bottom Water", ha="center")
ax.text(34, 3.75, "mixing")
ax.axhline(0, color=INK, lw=0.8)
ax.set(xlim=(-80, 80), ylim=(5.4, -0.95), xticks=[-60, -30, 0, 30, 60], yticks=range(6), ylabel="depth, km")
ax.set_xticklabels(["60° S", "30° S", "equator", "30° N", "60° N"])
fig.tight_layout()
save(fig)
