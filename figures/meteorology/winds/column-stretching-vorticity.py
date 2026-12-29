"""Relative vorticity gained by an air column that is stretched or squashed at 45 degrees north.

Conservation of potential vorticity (zeta + f) / H gives zeta_F = (H_F / H_0)(zeta_0 + f) - f.
Curves: a column starting at rest relative to the ground (zeta_0 = 0) and one starting with
cyclonic vorticity zeta_0 = 0.5 f. The marked point is the page's worked example, a column
squashed from 10 km to 8 km. Vorticity is shown in units of 1e-5 per second.
Used by content/meteorology/winds/vorticity-and-divergence-in-weather.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

f = 2 * 7.292e-5 * np.sin(np.radians(45))
r = np.array([0.6, 1.4])
fig, ax = plt.subplots(figsize=(6.4, 4.0))
for z0, c, ls, lab in [(0, BLUE, "-", "ζ₀ = 0"), (0.5 * f, RED, "--", "ζ₀ = 0.5 f")]:
    ax.plot(r, (r * (z0 + f) - f) / 1e-5, color=c, ls=ls, lw=2, label=lab)
ax.axhline(0, color=INK, lw=0.8)
ax.axvline(1, color=INK, lw=0.8, ls=":")
ax.plot([0.8], [(0.8 * f - f) / 1e-5], "o", color=INK, ms=7)
ax.text(0.82, (0.8 * f - f) / 1e-5 - 1.2, "10 km to 8 km", fontsize=12)
ax.set_xlabel("final depth / initial depth")
ax.set_ylabel("relative vorticity (10⁻⁵ s⁻¹)")
ax.set_xlim(0.6, 1.4)
ax.set_ylim(-6, 10)
ax.legend(frameon=False, fontsize=12, loc="upper left")
print(round(f, 7), round((0.8 * f - f) / 1e-5, 2))
save(fig)
