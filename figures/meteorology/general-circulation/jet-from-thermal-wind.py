"""Zonal wind from the thermal wind relation for an idealised front at 45 degrees."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

R, f, L = 287.0, 1.031e-4, 400e3
y = np.linspace(-1500e3, 1500e3, 61)
p = np.linspace(1000, 100, 46)
# strength of the contrast: full in the lower and middle troposphere, zero at 250 hPa, reversed above
g = np.interp(p, [100, 180, 250, 400, 1000], [-1, -0.8, 0, 1, 1])
Y, P = np.meshgrid(y, p)
G = np.repeat(g[:, None], y.size, 1)
dTdy = -(10 / L) * G / np.cosh(Y / L) ** 2          # K/m; total contrast 20 K
Z = -7.5 * np.log(P / 1000)
T = 288 - 6.5 * np.minimum(Z, 10.4) - 10 * G * np.tanh(Y / L)
lnp = np.log(p)
u = np.zeros_like(T)
for k in range(1, p.size):                          # du = (R/f) dT/dy dlnp, u = 0 at 1000 hPa
    u[k] = u[k - 1] + R / f * 0.5 * (dTdy[k] + dTdy[k - 1]) * (lnp[k] - lnp[k - 1])
print("max wind", u.max(), "at", p[np.unravel_index(u.argmax(), u.shape)[0]], "hPa")
fig, ax = plt.subplots(figsize=(6.6, 4.0))
ax.contourf(Y / 1e6, Z, u, [40, 60, 90], colors=[BLUE], alpha=0.18)
c = ax.contour(Y / 1e6, Z, u, [20, 40, 60], colors=BLUE, linewidths=1.8)
ax.clabel(c, fmt="%d m/s", fontsize=9)
c = ax.contour(Y / 1e6, Z, T - 273.15, [-60, -40, -20, 0], colors=RED, linewidths=1.1, linestyles="--")
ax.clabel(c, fmt="%d °C", fontsize=9)
i = np.unravel_index(u.argmax(), u.shape)
ax.text(0, Z[i], "J", ha="center", va="center", fontsize=15, weight="bold")
ax.set_xlabel("distance north of the front (1000 km)")
ax.set_ylabel("height (km)")
ax.set_xticks([-1, 0, 1])
ax.set_yticks([0, 5, 10, 15])
ax.set_ylim(0, 16)
ax.text(-1.45, 1.6, "warm side", fontsize=10)
ax.text(1.45, 1.6, "cold side", fontsize=10, ha="right")
save(fig)
