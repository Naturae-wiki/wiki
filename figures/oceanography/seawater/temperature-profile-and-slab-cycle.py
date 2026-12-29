import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: example cast of the GSW Oceanographic Toolbox documentation (pressure in dbar, temperature in deg C)
p = np.array([10, 50, 125, 250, 600, 1000])
t = np.array([28.7856, 28.4329, 22.8103, 10.2600, 6.8863, 4.4036])

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.9), gridspec_kw={"width_ratios": [1, 1.35]})
a.plot(t, p, "o-", color=RED, ms=5)
a.set_ylim(1050, 0)
a.set_xlim(0, 32)
a.set_xlabel("temperature (°C)")
a.set_ylabel("pressure (dbar), ≈ depth (m)")
a.text(15.5, 45, "warm surface layer", ha="center", va="center", fontsize=9)
a.text(18.5, 215, "thermocline", ha="left", va="center", fontsize=9)
a.text(9, 800, "cold deep water", ha="left", va="center", fontsize=9)

# Right: slab mixed layer, Q = Q0 cos w(t - 21 June), dT = Q0/(rho c h w) sin w(t - 21 June)
Q0, rho, c, year = 100, 1025, 3990, 3.156e7
w = 2*np.pi/year
m = np.linspace(0, 12, 73)
phase = 2*np.pi*(m - 5.67)/12
for h, col in ((25, RED), (50, OCHRE), (100, BLUE)):
    b.plot(m, Q0/(rho*c*h*w)*np.sin(phase), color=col, label=f"{h} m")
b.plot(m, 5*np.cos(phase), color=INK, ls="--", lw=1.2, label="heat flux")
b.axhline(0, color=INK, lw=0.6)
b.set_xticks(np.arange(12) + 0.5, list("JFMAMJJASOND"))
b.set_xlim(0, 12)
b.set_ylim(-6, 8.6)
b.set_xlabel("month")
b.set_ylabel("departure (K)")
b.legend(ncol=4, loc="upper center", fontsize=8, handlelength=1.4, columnspacing=1.0)
fig.tight_layout()
save(fig)
