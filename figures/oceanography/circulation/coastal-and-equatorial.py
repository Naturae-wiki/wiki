"""Two-layer coastal upwelling: interface at several times; equatorial Ekman transport with and without drag."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

OM, RE, RHO = 7.2921e-5, 6.371e6, 1025
f = 2 * OM * np.sin(np.radians(40))
H, gp = 60., 9.81 * 2 / RHO
M, R = .1 / (RHO * f), np.sqrt(gp * H) / f
x = np.linspace(0, 60, 61)
fig, ax = plt.subplots(1, 2, figsize=(8, 3.4))
a = ax[0]
for d in (0, 2, 4, 6):
    z = -(H - M / R * d * 86400 * np.exp(-x * 1e3 / R))
    a.plot(x, z, color=BLUE, lw=1 + d / 5, alpha=.4 + d / 10, label=f"{d} days")
arrow(a, (30, -6), (16, 0), color=RED)
a.text(38, -13, "Ekman transport", ha="center", color=RED, fontsize=9)
a.legend(loc="lower left", bbox_to_anchor=(.42, .42), ncol=2, fontsize=8, frameon=False)
a.text(42, -27, "light water", ha="center", fontsize=9)
a.text(42, -73, "dense water", ha="center", fontsize=9)
a.set(xlim=(0, 60), ylim=(-85, 0), xlabel="distance from the coast (km)", ylabel="height (m)")
b = ax[1]
F = lambda la: 2 * OM * np.sin(np.radians(la))
r = 1 / 86400
la = np.linspace(-15, 15, 121)
b.plot(la, .05 / RHO * F(la) / (F(la)**2 + r**2), color=RED)
for s in (-1, 1):
    l = s * np.linspace(3, 15, 40)
    b.plot(l, .05 / (RHO * F(l)), color=INK, ls="--", lw=1.3)
b.axhline(0, color=INK, lw=.7)
b.axvline(0, color=INK, lw=.7)
b.set(xlabel="latitude (°)", ylabel=r"$M_y$ (m$^2$/s)", xticks=[-15, -10, -5, 0, 5, 10, 15], xlim=(-15, 15))
fig.tight_layout()
save(fig)
