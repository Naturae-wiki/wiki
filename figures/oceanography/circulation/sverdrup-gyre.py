import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

rho, Om, R = 1025, 7.292e-5, 6.371e6
L = np.radians(30) * R
lat = np.linspace(15, 45, 41)
x = np.linspace(0, 6000, 25)  # km from the western side
ph = np.pi * (lat - 15) / 30
curl = -0.1 * np.pi / L * np.sin(ph)
beta = 2 * Om * np.cos(np.radians(lat)) / R
psi = -np.outer(curl / (rho * beta), (6000 - x) * 1e3) / 1e6

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.3), gridspec_kw=dict(width_ratios=[1, 2]))
a.plot(-0.1 * np.cos(ph), lat, color=OCHRE)
for p in (17, 21, 25, 35, 39, 43):
    arrow(a, (0, p), (-0.1 * np.cos(np.pi * (p - 15) / 30), 0), color=OCHRE, lw=1.4)
a.axvline(0, color=INK, lw=1)
a.set_xlim(-0.13, 0.13)
a.set_xticks([-0.1, 0, 0.1])
a.set_xlabel("wind stress $\\tau_x$ (N/m$^2$)")
a.set_ylabel("latitude (degrees north)")

lev = [4, 8, 12, 16, 20, 24]
c = b.contour(x, lat, psi, levels=lev, colors=BLUE, linewidths=1.5)
for q in lev:
    b.text(6000 * (1 - q / 27.94), 31, str(q), color=BLUE, ha="center", va="center",
           bbox=dict(fc="white", ec="none", pad=1.5))
for q in (8, 16):  # arrows along the two contours, computed from the slope of the contour
    for p in (22, 39):
        i = np.argmin(abs(lat - p))
        X = lambda j: 6000 - q * 1e6 * rho * beta[j] / -curl[j] / 1e3
        s = -1  # clockwise: southward everywhere in the interior
        b.annotate("", xy=(X(i + s), lat[i + s]), xytext=(X(i), lat[i]),
                   arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5, mutation_scale=16))
b.axvline(6000, color=INK, lw=3)
b.axvline(0, color=RED, lw=2, ls="--")
b.text(5900, 16.8, "dashed side: closed by\na boundary current", color=RED, va="center", ha="right", fontsize=10)
b.text(5900, 43.2, "eastern coast", ha="right")
b.set_xlim(0, 6050)
b.set_ylim(15, 45)
b.set_xlabel("distance from the western side (km)")
fig.tight_layout()
save(fig)
