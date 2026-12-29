"""Idealised zonal wind stress, Ekman vertical velocity, and Sverdrup gyres closed by a western current."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

OM, R, RHO = 7.2921e-5, 6.371e6, 1025
lat = np.linspace(15, 65, 51)


def tau(d):  # -0.10 at 15, +0.10 at 45, -0.03 at 65 degrees north (N/m2)
    return np.where(d < 45, -0.10 * np.cos(np.pi * (d - 15) / 30),
                    0.035 + 0.065 * np.cos(np.pi * (d - 45) / 20))


def slope(fun, d, e=1e-3):
    return (fun(d + e) - fun(d - e)) / (np.radians(2 * e) * R)


f = lambda d: 2 * OM * np.sin(np.radians(d))
wE = -slope(lambda d: tau(d) / (RHO * f(d)), lat) * 3.156e7      # m/yr
beta = 2 * OM * np.cos(np.radians(lat)) / R
curl = -slope(tau, lat)
x = np.r_[np.linspace(0, 700, 22), np.linspace(900, 6000, 18)]    # km
X, _ = np.meshgrid(x, lat)
int_ = (curl / (RHO * beta))[:, None] * (X - 6000) * 1e3 / 1e6
psi = int_ - int_[:, :1] * np.exp(-X / 150)

fig, ax = plt.subplots(1, 3, figsize=(8.2, 3.7), sharey=True, gridspec_kw=dict(width_ratios=[1, 1, 2.1]))
ax[0].plot(tau(lat), lat, color=INK)
ax[0].axvline(0, color=INK, lw=.7)
ax[0].set(xlabel=r"$\tau_x$ (N/m$^2$)", ylabel="latitude (°N)", ylim=(15, 65), xlim=(-.13, .13), xticks=[-.1, 0, .1])
ax[1].plot(wE, lat, color=INK)
ax[1].fill_betweenx(lat, wE, 0, where=wE < 0, color=RED, alpha=.35, lw=0)
ax[1].fill_betweenx(lat, wE, 0, where=wE > 0, color=BLUE, alpha=.35, lw=0)
ax[1].axvline(0, color=INK, lw=.7)
ax[1].set(xlabel=r"$w_\mathrm{E}$ (m/yr)")
ax[2].contour(x, lat, psi, levels=np.arange(5, 30, 10), colors=RED, linewidths=1.2)
ax[2].contour(x, lat, psi, levels=np.arange(-35, 0, 10), colors=BLUE, linestyles="solid", linewidths=1.2)
for x0, y0, dx, dy, c in [(4100, 32, 0, -5, RED), (4100, 52, 0, 5, BLUE)]:
    arrow(ax[2], (x0, y0), (dx, dy), color=c)
ax[2].text(2500, 30, "subtropical", color=RED, ha="center", va="center", backgroundcolor="white", fontsize=9)
ax[2].text(2500, 55, "subpolar", color=BLUE, ha="center", va="center", backgroundcolor="white", fontsize=9)
ax[2].set(xlabel="distance from the western coast (km)", xlim=(0, 6000))
fig.tight_layout()
save(fig)
