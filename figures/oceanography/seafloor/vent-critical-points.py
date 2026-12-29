import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# critical points (temperature in C, pressure in Pa)
Tc = np.array([375, 400, 407])
pc = np.array([218 * 101325, 280.5e5, 298.5e5])
zc = (pc - 101325) / (1025 * 9.81)

fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.plot(Tc, zc, "o--", color=BLUE, lw=1.4, ms=6)
for t, z, s in zip(Tc, zc, ["pure water", "2.24% NaCl", "3.2% NaCl"]):
    ax.text(t - 5, z + 40, s, ha="right", va="top", color=BLUE, fontsize=9)
ax.text(352, 1800, "critical points", color=BLUE, fontsize=10)

ax.errorbar([380], [2600], xerr=[30], fmt="s", color=OCHRE, capsize=3)
ax.text(414, 2620, "East Pacific Rise, 1979", color=OCHRE, fontsize=9, va="center")
ax.plot([464], [2996], "s", color=RED)
ax.text(464, 3130, "Sister Peak\n(brief pulse)", color=RED, fontsize=9, ha="center", va="top")
ax.plot([401], [5000], "s", color=RED)
ax.text(407, 5000, "Beebe, 2.3% NaCl", color=RED, fontsize=9, va="center")
ax.set_xlim(335, 490)
ax.set_ylim(5500, 1500)
ax.set_xlabel("temperature (°C)")
ax.set_ylabel("depth (m)")
save(fig)
