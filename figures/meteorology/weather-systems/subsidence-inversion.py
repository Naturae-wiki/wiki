"""Idealised temperature profile before and after subsidence, computed with adiabatic sinking and a mixed layer."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.6, 4.3))
z0 = np.array([0, 4.5])
ax.plot(15 - 6.5 * z0, z0, "--", color=INK)
# air that starts at z0 <= 3 km sinks by z0/2; higher air sinks by 1.5 km
s = np.array([2.0, 3.0, 6.0])
z = np.where(s <= 3, s / 2, s - 1.5)
T = 15 - 6.5 * s + 9.8 * (s - z)
# lowest kilometre stirred to the dry adiabat, keeping its mean temperature (13.4 °C)
T_low = np.array([13.4 + 4.9, 13.4 - 4.9])
ax.plot(np.r_[T_low, T], np.r_[[0, 1], z], color=RED)
arrow(ax, (-4.5, 3.0), (14.7 - 0.45, -1.5 + 0.04), color=BLUE, lw=1.6)
ax.text(3.4, 2.75, "sinking air warms\nat 9.8 K/km", color=BLUE, fontsize=10)
ax.text(-13.6, 3.2, "before", fontsize=11); ax.text(-1.2, 3.55, "after", color=RED, fontsize=11)
ax.text(12.4, 1.0, "inversion", color=RED, fontsize=11, va="center")
ax.text(5.6, 0.35, "stirred\nlayer", fontsize=10, ha="center", va="center")
ax.set(xlabel="temperature (°C)", ylabel="height (km)", xlim=(-15, 20), ylim=(0, 4), xticks=[-10, 0, 10, 20], yticks=[0, 1, 2, 3, 4])
fig.tight_layout()
save(fig)
