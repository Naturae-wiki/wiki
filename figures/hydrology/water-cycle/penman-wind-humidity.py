import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save
T, Rn, lam = 20 + 273.15, 14.0, 2.45
es = np.exp(21.07 - 5336 / T) * 0.133322  # kPa
slope = 5336 / T**2 * es
gam = 0.0016286 * 101.3 / lam


def evap(u, rh):
    return (slope * Rn + gam * 6.43 * (1 + 0.536 * u) * es * (1 - rh)) / (slope + gam) / lam


u = np.linspace(0, 6, 25)
fig, ax = plt.subplots(figsize=(6.0, 3.8))
for rh, c in [(0.3, RED), (0.6, OCHRE), (0.8, GREEN), (1.0, BLUE)]:
    ax.plot(u, evap(u, rh), color=c, lw=2)
    ax.text(6.1, evap(6, rh), f"{rh:.0%}", color=c, va="center", fontsize=10)
ax.plot(2, evap(2, 0.6), "o", color=INK)
ax.set_xlim(0, 6)
ax.set_ylim(0, 10)
ax.set_xlabel("wind speed (m/s)")
ax.set_ylabel("evaporation (mm/day)")
save(fig)
