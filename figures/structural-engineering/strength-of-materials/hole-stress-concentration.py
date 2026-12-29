"""Left: hoop stress beside a circular hole in a wide plate (Kirsch). Right: factors for a plate of finite width."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.6))
q = np.linspace(0, 2 * np.pi, 37)
ax.fill(np.cos(q), np.sin(q), facecolor="#dcd6cc", edgecolor=INK, lw=1.2)
r = np.concatenate([np.linspace(1, 2, 15), np.linspace(2.2, 5, 9)])
f = (2 + r**-2 + 3 * r**-4) / 2
for s in (1, -1):
    ax.plot(s * r, f, color=RED, lw=2)
    ax.plot([s, s], [0, 3], color=RED, lw=1)
    ax.plot([s, 5 * s], [0, 0], color=INK, lw=1)
    for x in (1.5, 3):
        arrow(ax, (s * x, 0), (0, (2 + x**-2 + 3 * x**-4) / 2), BLUE, lw=1.1)
ax.axhline(1, color=INK, lw=0.9, ls="--")
ax.text(0, 0, "hole", ha="center", va="center")
ax.text(1.15, 3.0, r"$3\sigma$", color=RED, va="center")
ax.text(4.4, 1.25, r"$\sigma$", color=INK)
ax.set_xlim(-5, 5); ax.set_ylim(-1.3, 3.5); ax.set_aspect("equal")
ax.set_xticks([-4, -2, 0, 2, 4]); ax.set_yticks([0, 1, 2, 3]); bx.set_xticks([0, 0.2, 0.4, 0.6])
ax.set_xlabel("distance / hole radius"); ax.set_ylabel(r"stress / $\sigma$")
ax.set_title("Wide plate")

x = np.linspace(0, 0.6, 31)
K = 2 + (1 - x) ** 3
bx.plot(x, K / (1 - x), color=RED, lw=2, ls="--"); bx.plot(x, K, color=BLUE, lw=2)
bx.plot([0.2, 0.2], [K[10] / 0.8, K[10]], "o", color=INK, ms=6)
bx.text(0.215, K[10] + 0.12, "%.2f" % K[10]); bx.text(0.19, K[10] / 0.8 + 0.15, "%.2f" % (K[10] / 0.8), ha="right")
bx.text(0.44, 4.25, "on gross\nstress", color=RED, ha="right", va="center")
bx.text(0.45, 1.9, "on net stress", color=BLUE, ha="center", va="center")
bx.set_xlim(0, 0.6); bx.set_ylim(0, 5.5)
bx.set_xlabel("hole diameter / width"); bx.set_ylabel("factor")
bx.set_title("Plate of finite width")
fig.tight_layout()
save(fig)
