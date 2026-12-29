import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

S = 1361.0  # W/m2


def Q(lat, eps, e, varpi, lam=90.0):
    """Daily mean insolation; lam = solar longitude, varpi = longitude of perihelion (degrees)."""
    p, d = np.radians(lat), np.arcsin(np.sin(np.radians(eps)) * np.sin(np.radians(lam)))
    H = np.arccos(np.clip(-np.tan(p) * np.tan(d), -1, 1))
    a_r2 = ((1 + e * np.cos(np.radians(lam - varpi))) / (1 - e**2)) ** 2
    return S / np.pi * a_r2 * (H * np.sin(p) * np.sin(d) + np.cos(p) * np.cos(d) * np.sin(H))


lat = np.linspace(-89.9, 89.9, 121)
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.5), sharey=True)
a.plot(Q(lat, 24.5, 0, 0) - Q(lat, 22.1, 0, 0), lat, color=BLUE, label="tilt")
a.plot(Q(lat, 23.44, 0.0167, 90) - Q(lat, 23.44, 0.0167, 270), lat, color=RED, label="precession")
a.axhline(65, color=INK, lw=0.7, ls=":")
a.text(-31, 67, "65° N", fontsize=9)
a.axvline(0, color=INK, lw=0.7)
a.set(xlabel=r"change (W/m$^2$)", ylabel="latitude (degrees)", ylim=(-90, 90), yticks=range(-90, 91, 30), xlim=(-32, 65))
a.legend(loc="lower right", frameon=False)
a.text(0, 1.03, "(a) June solstice", transform=a.transAxes, fontsize=10)

lam = np.arange(0, 360, 2.0)  # circular orbit: equal steps of longitude are equal times
ann = lambda eps: np.mean([Q(lat, eps, 0, 0, x) for x in lam], axis=0)
b.plot(ann(24.5) - ann(22.1), lat, color=BLUE)
b.axvline(0, color=INK, lw=0.7)
b.set(xlabel=r"change (W/m$^2$)", xlim=(-6, 19))
b.text(0, 1.03, "(b) annual mean, tilt", transform=b.transAxes, fontsize=10)
fig.tight_layout()
save(fig)
