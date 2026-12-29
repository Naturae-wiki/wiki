"""Mole fractions of the main gases of air on a logarithmic scale, with the range of water vapour.
Used by the page meteorology/atmosphere/composition-of-the-atmosphere."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

gases = ["Nitrogen N2", "Oxygen O2", "Argon Ar", "Carbon dioxide CO2"]
frac = np.array([78.08, 20.95, 0.93, 0.04]) / 100
fig, ax = plt.subplots(figsize=(6.4, 3.0))
y = np.arange(len(gases))[::-1] + 1
ax.barh(y, frac, color=BLUE, height=0.6, left=1e-6)
for yi, f in zip(y, frac):
    ax.text(f * 1.4, yi, f"{100*f:g} %", va="center", fontsize=12, color=INK)
ax.plot([1e-5, 5e-2], [0, 0], color=OCHRE, lw=6, solid_capstyle="butt")
ax.text(1e-5, -0.55, "water vapour: 10 ppm (coldest air) to 5 % (hot, humid air)", fontsize=12, color=INK)
ax.set_yticks(list(y) + [0], gases + ["Water vapour"])
ax.set_xscale("log"); ax.set_xlim(1e-6, 5)
ax.set_xticks([1e-6, 1e-4, 1e-2, 1], ["1 ppm", "100 ppm", "1 %", "100 %"])
ax.set_ylim(-1.0, 4.6)
ax.minorticks_off()
ax.set_xlabel("mole fraction in air (log scale)")
fig.tight_layout()
save(fig)
