import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Values computed with the GSW Oceanographic Toolbox (TEOS-10)
# Left: in-situ temperature of water with potential temperature 1 °C, absolute salinity 34.7 g/kg
p = np.arange(0, 11001, 1000)
t = [1.0, 1.052, 1.123, 1.21, 1.313, 1.432, 1.565, 1.711, 1.869, 2.039, 2.219, 2.409]
# Right: density of A (-0.5 °C, 34.85 g/kg) minus B (2.2 °C, 35.07 g/kg), both moved to the pressure q
q = np.arange(0, 6001, 500)
d = [-0.0008, 0.0396, 0.0796, 0.119, 0.1578, 0.1959, 0.2333, 0.2701, 0.306, 0.3412, 0.3756, 0.4091, 0.4419]

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.9))
a.plot(t, p, color=RED, label=r"measured $T$")
a.plot([1, 1], [0, 11000], color=BLUE, ls="--", label=r"potential $\theta$")
a.set_ylim(11000, 0)
a.set_xlim(0.8, 2.6)
a.set_xlabel("temperature (°C)")
a.set_ylabel("pressure (dbar)")
a.legend(loc="upper right", fontsize=9)

b.plot(d, q, color=INK)
b.axvline(0, color=INK, lw=0.6)
for r, name in ((0, r"$\sigma_0$"), (2000, r"$\sigma_2$"), (4000, r"$\sigma_4$")):
    i = r//500
    b.plot(d[i], r, "o", color=GREEN, ms=6, clip_on=False, zorder=5)
    b.text(d[i] + 0.03, r + (150 if r == 0 else -120), name, fontsize=11, va="center")
b.set_ylim(6000, 0)
b.set_xlim(-0.05, 0.5)
b.set_xlabel(r"$\rho_A-\rho_B$ (kg/m$^3$)")
b.set_ylabel("reference pressure (dbar)")
fig.tight_layout()
save(fig)
