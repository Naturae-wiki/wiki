"""Temperature-depth diagrams for decompression melting and flux melting (simplified curves)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

z = np.array([0, 150])
dry = 1150 + 3.5 * z
fig, axs = plt.subplots(1, 2, figsize=(8.6, 4.5), layout="constrained")
for ax in axs:
    ax.plot(dry, z, color=RED, lw=2)
    ax.set(xlim=(0, 1800), ylim=(150, 0), xlabel="Temperature (°C)", xticks=[0, 500, 1000, 1500])
    ax.set_yticks([0, 50, 100, 150])
    ax.fill_betweenx(z, dry, 1800, color=RED, alpha=0.12, lw=0)
axs[0].set_ylabel("Depth (km)")

ax = axs[0]
ax.set_title("Decompression", fontsize=11)
zl = np.array([0, 20, 40, 60, 80, 90, 100, 110, 120, 150])
tl = np.array([0, 300, 600, 890, 1150, 1270, 1345, 1382, 1398, 1410])
ax.plot(tl, zl, color=INK, lw=1.6, ls="--")
zm = 200 / 3.1
ax.plot([1350 + 0.4 * 150, 1350 + 0.4 * zm], [150, zm], color=BLUE, lw=2.4)
# above the solidus: part of the heat goes into melting
k = 3.1 / 920
zz = np.linspace(zm, 7, 5)
ax.plot(1350 + 0.4 * zz - 320 * k * (zm - zz), zz, color=BLUE, lw=2.4, ls=":")
ax.plot(1350 + 0.4 * zm, zm, "o", color=INK, ms=6)
ax.annotate("melting\nstarts", (1350 + 0.4 * zm, zm), (560, 26), fontsize=9.5, va="center",
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.text(480, 82, "old plate\ngeotherm", fontsize=9.5, ha="center", va="center")
ax.text(1330, 137, "rising\nmantle", color=BLUE, fontsize=9.5, ha="right", va="center")
ax.text(1575, 112, "dry\nsolidus", color=RED, fontsize=9.5, ha="left", va="center")
ax.text(1590, 25, "partly\nmelted", color=INK, fontsize=9.5, ha="center", va="center")

ax = axs[1]
ax.set_title("Flux (water)", fontsize=11)
zw = np.array([0, 5, 10, 20, 30, 45, 60, 80, 100, 125, 150])
tw = np.array([1150, 1085, 1050, 1005, 975, 930, 890, 840, 800, 785, 780])
ax.plot(tw, zw, color=RED, lw=2, ls="-.")
ax.plot(1200, 100, "s", color=BLUE, ms=8)
ax.annotate("mantle\nwedge", (1200, 100), (1230, 122), fontsize=9.5, ha="center", va="center")
ax.annotate("", (815, 88), (1440, 88), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))
ax.text(1130, 80, "add water", fontsize=9.5, ha="center", va="center")
ax.text(610, 40, "wet\nsolidus", color=RED, fontsize=9.5, ha="center", va="center")
ax.text(1560, 25, "dry\nsolidus", color=RED, fontsize=9.5, ha="center", va="center")
save(fig)
