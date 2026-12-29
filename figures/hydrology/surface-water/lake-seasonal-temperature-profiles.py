import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Schematic profiles for a dimictic lake 30 m deep (not observations)
z = np.linspace(0, 30, 90)
summer = 6 + 14 / (1 + np.exp((z - 10) / 1.0))
turn = np.full_like(z, 4.0)
winter = 4 - 4 * np.exp(-z / 2.0)

fig, ax = plt.subplots(figsize=(5.6, 4.2))
ax.axhspan(7, 13, color=OCHRE, alpha=0.13, lw=0)
ax.plot(winter, z, color=BLUE, label="winter, under ice")
ax.plot(turn, z, color=GREEN, ls="--", label="spring and autumn turnover")
ax.plot(summer, z, color=RED, label="summer")
ax.text(14.2, 3.8, "epilimnion", fontsize=9.5)
ax.text(18.2, 10.4, "metalimnion", fontsize=9.5)
ax.text(8, 17, "hypolimnion", fontsize=9.5)
ax.set_xlim(-0.5, 24)
ax.set_ylim(30, 0)
ax.set_xlabel("temperature (°C)")
ax.set_ylabel("depth (m)")
ax.legend(loc="lower right", frameon=False)
save(fig)
