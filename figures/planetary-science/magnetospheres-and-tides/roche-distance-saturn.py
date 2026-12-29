"""Roche distance around Saturn as a function of the satellite's density, for a rigid
synchronously rotating moon (factor 1.44) and a fluid moon (factor 2.44), with Saturn's
main rings (inner edge of the C ring to outer edge of the A ring) shaded.
Used by planetary-science/magnetospheres-and-tides/roche-limit."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

rho_p = 700.0                       # Saturn mean density, kg/m^3
rho = np.linspace(300, 3000, 40)    # satellite density, kg/m^3
f = (rho_p / rho) ** (1 / 3)

fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.axhspan(1.236, 2.267, color="#d5e1ea", zorder=0)
ax.text(2950, 1.97, "main rings\n(C ring to A ring)", ha="right", va="center", fontsize=12, color=BLUE)
ax.plot(rho, 2.44 * f, color=RED, lw=2)
ax.plot(rho, 1.44 * f, color=INK, lw=2, ls="--")
ax.text(420, 2.95, "fluid moon, 2.44", color=RED, fontsize=12, ha="left")
ax.text(1900, 0.76, "rigid moon, 1.44", color=INK, fontsize=12, ha="left")
ax.set_xlim(300, 3000)
ax.set_ylim(0.6, 3.8)
ax.set_xticks([500, 1000, 1500, 2000, 2500, 3000])
ax.set_yticks([1, 1.5, 2, 2.5, 3, 3.5])
ax.set_xlabel("density of the satellite (kg/m³)")
ax.set_ylabel("Roche distance (Saturn radii)")
fig.tight_layout()
save(fig)
