"""Propellant fraction needed against velocity change (rocket equation, exhaust speed
3.1 km/s), with the velocity changes at Mars computed on the page for a flyby, capture into
an elliptical or a low circular orbit, and an idealized sample-return round trip.
Used by planetary-science/exploration-methods/spacecraft-mission-architectures."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

ve = 3.1                                  # exhaust speed, km/s
dv = np.linspace(0, 9, 46)
frac = 1 - np.exp(-dv / ve)
cases = [(0.0, "flyby"), (0.91, "elliptical\norbit"), (2.08, "low circular\norbit"),
         (7.66, "sample return\nround trip")]

fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(dv, 100 * frac, color=INK, lw=2)
for x, lab in cases:
    y = 100 * (1 - np.exp(-x / ve))
    ax.plot([x], [y], "o", color=RED, ms=7)
    dy, ha = (-14, "left") if x < 7 else (-16, "right")
    if x == 0:
        ax.text(-0.15, 9, lab, color=RED, fontsize=12, ha="right", va="center")
        continue
    ax.text(x + (0.25 if x < 7 else -0.2), y + dy, lab, color=RED, fontsize=12, ha=ha, va="center")
ax.set_xlim(-1.3, 9)
ax.set_ylim(-5, 105)
ax.set_xticks([0, 2, 4, 6, 8])
ax.set_yticks([0, 25, 50, 75, 100])
ax.set_xlabel("velocity change after leaving Earth (km/s)")
ax.set_ylabel("propellant, % of mass")
fig.tight_layout()
save(fig)
