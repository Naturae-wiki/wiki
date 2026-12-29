"""Penman-Monteith latent heat flux against surface resistance for a rough and a smooth canopy.
Used by hydrology/water-cycle/evapotranspiration."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A, DE, D, G, RC = 400.0, 935.0, 144.7, 66.0, 1.2 * 1005


def le(rs, ra):
    return (D * A + RC * DE / ra) / (D + G * (1 + rs / ra))


rs = np.concatenate([np.linspace(0, 60, 40), np.linspace(65, 300, 40)])
fig, ax = plt.subplots(figsize=(6.4, 4))
ax.plot(rs, le(rs, 10), color=GREEN, lw=2.4)
ax.plot(rs, le(rs, 100), color=OCHRE, lw=2.4, ls="--")
ax.axhline(A, color=INK, lw=1, ls=":")
ax.text(296, A + 14, "available energy", ha="right", color=INK)
ax.text(24, 620, "rough canopy, $r_a$ = 10 s/m", color=GREEN)
ax.text(296, 262, "smooth canopy, $r_a$ = 100 s/m", color=OCHRE, ha="right")
for ra, c in ((10, GREEN), (100, OCHRE)):
    ax.plot([0, 100], [le(0, ra), le(100, ra)], "o", color=c)
ax.set_xlabel("surface resistance $r_s$ (s/m)")
ax.set_ylabel("latent heat flux (W/m²)")
ax.set_xlim(-5, 300)
ax.set_ylim(0, 860)
save(fig)
