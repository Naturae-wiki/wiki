import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.3))
mu, J2, R = 3.986004e14, 1.08263e-3, 6.378137e6
i = np.linspace(0, 180, 31)
for h, col, ls in ((400, INK, "-"), (800, BLUE, "--"), (2000, RED, "-.")):
    r = R + h * 1e3
    k = 1.5 * J2 * (R / r) ** 2 * np.sqrt(mu / r**3) * 86400 * 180 / np.pi
    a.plot(i, -k * np.cos(np.radians(i)), color=col, ls=ls, label=f"{h}")
    a.plot(np.degrees(np.arccos(-0.98565 / k)), 0.98565, "o", color=col, ms=5)
a.axhline(0, color=INK, lw=0.7)
a.axhline(0.98565, color=OCHRE, lw=1.2)
a.text(4, 1.35, "Sun", color=OCHRE)
a.set_xlim(0, 180)
a.set_ylim(-9, 9)
a.set_xticks([0, 90, 180])
a.set_yticks([-5, 0, 5])
a.set_xlabel("inclination (degrees)")
a.set_ylabel("node drift (degrees/day)")
a.legend(loc="lower right", frameon=False, title="km")

h = np.geomspace(200, 1e5, 20)
r = R + h * 1e3
lines = [(mu / r**2, INK, "-", "central", 300, 14),
         (1.5 * J2 * mu * R**2 / r**4, BLUE, "-", "flattening", 300, 2.4e-2),
         (2 * 4.9028e12 * r / 3.844e8**3, RED, "--", "Moon", 260, 2.2e-6),
         (2 * 1.32712e20 * r / 1.495979e11**3, OCHRE, "-.", "Sun", 1300, 1.7e-7),
         (0 * r + 1.18e-7, INK, ":", "sunlight", 260, 3.2e-8)]
for y, col, ls, s, x, yt in lines:
    b.loglog(h, y, color=col, ls=ls)
    b.text(x, yt, s, color=col)
b.axvline(35786, color=INK, lw=0.7)
b.text(32000, 2.5e-9, "GEO", ha="right")
b.set_ylim(1e-9, 100)
b.set_xlim(200, 1e5)
b.set_yticks([1e-6, 1e-3, 1])
b.minorticks_off()
b.set_xlabel("altitude (km)")
b.set_xticks([1e3, 1e5])
b.set_ylabel("m/s$^2$")
fig.tight_layout()
save(fig)
