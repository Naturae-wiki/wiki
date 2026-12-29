"""Fall speed of hail against diameter: balance of weight and drag, with two published estimates."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

D = np.linspace(0.0005, 0.12, 60)


def v(D, cd, rho):
    return np.sqrt(4 * 9.81 * 900 * D / (3 * cd * rho))


fig, ax = plt.subplots(figsize=(6.0, 3.7))
ax.plot(D * 100, v(D, 0.6, 1.2), color=BLUE)
ax.plot(D * 100, v(D, 0.6, 0.7), color=RED, ls="--")
ax.plot([1, 8], [9, 48], "o", color=INK)
ax.axhline(49, color=INK, lw=0.9, ls=":")
ax.text(0.15, 50.5, "very strong updraught, 49 m/s", fontsize=9.5)
ax.text(8.4, 33, "near the ground", color=BLUE, fontsize=10)
ax.text(4.9, 40.5, "at 5 km", color=RED, fontsize=10, ha="right")
ax.annotate("published\nestimates", (1, 9), xytext=(2.6, 5), fontsize=9.5, va="center",
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.set_xlabel("diameter (cm)")
ax.set_ylabel("fall speed (m/s)")
ax.set_xlim(0, 12)
ax.set_ylim(0, 60)
ax.set_xticks([0, 4, 8, 12])
ax.set_yticks([0, 20, 40, 60])
save(fig)
