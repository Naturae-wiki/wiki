import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: schematic summer and winter profiles over the same permanent thermocline
z = np.linspace(0, 1000, 201)
perm = 4 + 11*np.exp(-np.maximum(z - 150, 0)/300)
summer = perm + 8/(1 + np.exp((z - 40)/9))

# Right: buoyancy frequency squared between levels of the GSW example cast
p = [10, 50, 125, 250, 600, 1000]
NT = np.array([2.96e-5, 2.249e-4, 2.282e-4, 1.535e-5, 8.55e-6])
NS = np.array([3.18e-5, 1.27e-5, -1.04e-5, -2.35e-6, -0.08e-6])

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4))
a.plot(perm, z, color=BLUE, label="late winter")
a.plot(summer, z, color=RED, ls="--", label="late summer")
a.set_ylim(1000, 0)
a.set_xlim(2, 26)
a.set_xlabel("temperature (°C)")
a.set_ylabel("depth (m)")
a.text(17, 105, "seasonal thermocline", fontsize=9, va="center")
a.text(11.5, 370, "permanent thermocline", fontsize=9, va="center")
a.legend(loc="lower right", fontsize=9)

for i in range(5):
    b.fill_betweenx([p[i], p[i+1]], 0, 1e4*NT[i], color=RED, alpha=0.55, lw=0, label="temperature" if i == 0 else None)
    b.plot([1e4*(NT[i] + NS[i])]*2, [p[i], p[i+1]], color=INK, lw=2, label="total" if i == 0 else None)
    b.fill_betweenx([p[i], p[i+1]], 0, 1e4*NS[i], color=BLUE, alpha=0.75, lw=0, label="salinity" if i == 0 else None)
b.axvline(0, color=INK, lw=0.6)
b.set_ylim(1000, 0)
b.set_xlim(-0.3, 2.7)
b.set_xlabel(r"$N^2$ ($10^{-4}$ s$^{-2}$)")
b.set_ylabel("pressure (dbar)")
b.legend(loc="lower right", fontsize=9)
fig.tight_layout()
save(fig)
