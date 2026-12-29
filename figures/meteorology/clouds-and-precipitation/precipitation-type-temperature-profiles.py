"""Idealised temperature profiles for snow, rain, ice pellets and freezing rain."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

# height knots (km) and temperatures (deg C); illustrative, not measured
cases = [
    ("Snow", [0, 4], [-2, -20]),
    ("Rain", [0, 2, 4], [10, -1, -14]),
    ("Ice pellets", [0, 1.0, 1.5, 2.1, 2.8, 4], [-7, -8, 0, 2, 0, -9]),
    ("Freezing rain", [0, 0.25, 0.45, 1.6, 2.6, 4], [-3, -3, 0, 5, 0, -9]),
]
notes = [
    [(3.4, "snow"), (0.6, "snow")],
    [(3.4, "snow"), (1.15, "melts"), (0.35, "rain")],
    [(3.4, "snow"), (2.1, "melts"), (0.55, "refreezes")],
    [(3.4, "snow"), (1.6, "melts"), (0.14, "supercooled")],
]
fig, axes = plt.subplots(1, 4, figsize=(8.6, 3.7), sharey=True)
for ax, (name, h, t), ns in zip(axes, cases, notes):
    warm = {"Rain": ([0, 0, 10], [0, 20 / 11, 0])}.get(name) or ([q for q in t if q >= 0], [q for q, s in zip(h, t) if s >= 0])
    if len(warm[0]) > 2:
        ax.fill(*warm, color=RED, alpha=0.25, lw=0)
    ax.axvline(0, color=INK, lw=0.9, ls="--")
    ax.plot(t, h, color=INK)
    for y, s in ns:
        left = y < 3 and name != "Snow"
        ax.text(-21.6 if left else 11.5, y, s, ha="left" if left else "right", va="center", fontsize=9.5,
                color=RED if s == "melts" else BLUE)
    ax.set_title(name, fontsize=11)
    ax.set_xlim(-22, 12)
    ax.set_xticks([-10, 0, 10])
    ax.set_ylim(0, 4)
    ax.set_yticks([0, 2, 4])
axes[0].set_ylabel("height (km)")
fig.supxlabel("air temperature (°C)", fontsize=11, y=0.02)
fig.subplots_adjust(bottom=0.17, wspace=0.12)
save(fig)
