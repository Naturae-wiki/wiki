import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Values computed with the GSW Oceanographic Toolbox (TEOS-10), absolute salinity 35.165 g/kg
T = [-1.8, 0, 2, 4, 6, 8, 10, 12, 15, 18, 21, 25, 30]
alpha = {0: [0.2878, 0.5299, 0.7827, 1.0206, 1.2458, 1.4598, 1.6641, 1.8599, 2.1397, 2.405, 2.6574, 2.976, 3.3466],
         2000: [0.865, 1.0638, 1.2725, 1.4699, 1.6577, 1.8371, 2.0091, 2.1747, 2.4126, 2.6394, 2.8566, 3.1328, 3.4579],
         4000: [1.3763, 1.5384, 1.7093, 1.8718, 2.0271, 2.1763, 2.3201, 2.4592, 2.6601, 2.8533, 3.0396, 3.2787, 3.5642]}
# mixtures of 0 °C, 33.966 g/kg with 8 °C, 35.000 g/kg: density excess over the equal parents
excess = [0.0, 0.0378, 0.0666, 0.0868, 0.0984, 0.1017, 0.0969, 0.0842, 0.0637, 0.0356, 0.0]

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.8))
for (p, v), c, ls in zip(alpha.items(), (RED, OCHRE, BLUE), ("-", "--", "-.")):
    a.plot(T, v, color=c, ls=ls, label=f"{p} dbar")
a.set_xlabel("temperature (°C)")
a.set_ylabel(r"$\alpha$ ($10^{-4}$ K$^{-1}$)")
a.set_xlim(-2, 30)
a.set_ylim(0, 3.8)
a.legend(loc="lower right", fontsize=9)

x = np.linspace(0, 1, 11)
xx = np.linspace(0, 1, 101)
b.plot(xx, 4*0.0990*xx*(1 - xx), color=INK, lw=1.3, label="quadratic estimate")
b.plot(x, excess, "o", color=GREEN, ms=5, label="TEOS-10")
b.set_xlabel("mass fraction of the warm water")
b.set_ylabel(r"density excess (kg/m$^3$)")
b.set_xlim(-0.02, 1.02)
b.set_ylim(0, 0.125)
b.legend(loc="lower center", fontsize=9)
fig.tight_layout()
save(fig)
