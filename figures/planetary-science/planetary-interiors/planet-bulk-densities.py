"""Mean density of the eight planets as tabulated in OpenStax Astronomy 2e (mean radii; the giants'
equatorial diameters would give values about 5 to 10 per cent too low),
against the densities of ice, crustal rock and iron at room pressure.
Used by planetary-science/planetary-interiors/bulk-density-and-planetary-composition."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

names = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
rho = np.array([5.4, 5.2, 5.5, 3.9, 1.3, 0.7, 1.3, 1.6])                    # g/cm^3

plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
fig, ax = plt.subplots(figsize=(6.4, 3.6))
x = np.arange(8)
ax.bar(x[:4], rho[:4], color=OCHRE)
ax.bar(x[4:], rho[4:], color=BLUE)
for xi, r in zip(x, rho):
    ax.text(xi, r + (0.5 if r < 0.92 else 0.15), f"{r:.1f}", ha="center", fontsize=11)
for val, lab in [(0.92, "ice"), (3.0, "crustal rock"), (7.9, "iron")]:
    ax.axhline(val, color=INK, lw=0.8, ls="--")
    ax.text(9.3, val, lab, ha="right", va="center", fontsize=11, backgroundcolor="white")
ax.set_xticks(x)
ax.set_xticklabels(names, rotation=30, fontsize=11)
ax.set_ylabel("mean density (g/cm³)")
ax.set_ylim(0, 8.8)
ax.set_xlim(-0.6, 9.4)
ax.axvline(3.5, color=INK, lw=0.8)
ax.text(1.5, 7.0, "terrestrial planets", ha="center", fontsize=11)
ax.text(5.5, 7.0, "giant planets", ha="center", fontsize=11)
save(fig)
