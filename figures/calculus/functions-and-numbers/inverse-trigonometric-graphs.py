"""Graphs of arcsine, arccosine and arctangent with their principal ranges."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(1, 3, figsize=(8.8, 3.6), sharey=True, gridspec_kw=dict(width_ratios=[1, 1, 1.8]))
t = np.linspace(-np.pi / 2, np.pi / 2, 100)
ax[0].plot(np.sin(t), t, color=RED)
ax[0].plot([-1, 1], [-np.pi / 2, np.pi / 2], "o", color=RED, ms=5)
ax[0].text(-1.12, 2.7, r"$\arcsin y$", color=RED, fontsize=12)
t = np.linspace(0, np.pi, 100)
ax[1].plot(np.cos(t), t, color=BLUE)
ax[1].plot([1, -1], [0, np.pi], "o", color=BLUE, ms=5)
ax[1].text(0.05, 2.3, r"$\arccos y$", color=BLUE, fontsize=13)
y = np.linspace(-6, 6, 150)
ax[2].plot(y, np.arctan(y), color=GREEN)
for v in (-np.pi / 2, np.pi / 2):
    ax[2].axhline(v, color=INK, lw=0.9, ls="--")
ax[2].text(-5.6, 2.3, r"$\arctan y$", color=GREEN, fontsize=13)
for a in ax:
    a.axhline(0, color=INK, lw=0.7)
    a.axvline(0, color=INK, lw=0.7)
    a.set_xlabel("$y$")
    a.set_ylim(-1.8, 3.35)
for a in ax[:2]:
    a.set_xlim(-1.2, 1.3)
    a.set_xticks([-1, 0, 1])
ax[0].set_yticks([-np.pi / 2, 0, np.pi / 2, np.pi], [r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
ax[0].set_ylabel("angle (radians)")
save(fig)
