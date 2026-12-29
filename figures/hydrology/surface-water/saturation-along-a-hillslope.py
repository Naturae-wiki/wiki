"""Lateral flow supplied by steady recharge and lateral flow the soil can carry, along a concave hillslope.
Used by hydrology/surface-water/runoff-generation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

T = 10.0  # m2/day
x = np.linspace(0, 100, 60)
fig, ax = plt.subplots(figsize=(6.6, 4.1))
ax.plot(x, T * (0.30 - 0.0026 * x), color=INK, lw=2.6)
ax.text(3, 3.12, "greatest flow the soil can carry", color=INK)
for R, c, mk in ((0.005, GREEN, "o"), (0.01, BLUE, "s"), (0.02, RED, "^")):
    xs = 0.30 * T / (R + 0.0026 * T)
    print(R, xs, 100 - xs)
    ax.plot(x, R * x, color=c, lw=2)
    ax.plot([xs], [R * xs], mk, color=c, label=f"{R * 1000:.0f} mm/day")
    ax.plot([xs, xs], [0, R * xs], color=c, lw=1, ls=":")
ax.set_xlabel("distance from the divide (m)")
ax.set_ylabel("flow per metre of width (m²/day)")
ax.set_xlim(0, 100)
ax.set_ylim(0, 3.4)
ax.legend(frameon=False, loc="upper right", title="recharge")
save(fig)
