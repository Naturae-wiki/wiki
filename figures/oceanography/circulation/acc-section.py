"""Model density section across the ACC with its thermal-wind speed, and the speed/transport profiles of the worked example."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save
from matplotlib.colors import LinearSegmentedColormap

G, RHO, FF = 9.81, 1025, 1.223e-4
h, H, W, DR = 1300., 4000., 800e3, 1.0
y = np.linspace(0, 800, 33)                 # km, northwards
z = -np.linspace(0, H, 33)
Y, Z = np.meshgrid(y, z)
# density excess: deep value minus a light layer that thickens northwards by DR, mostly in the middle
w = 150.
s = .5 * (1 + np.tanh((Y - 400) / w) / np.tanh(400 / w))
rho = 27.9 - (0.35 + DR * s) * np.exp(Z / h)
dsdy = .5 / np.cosh((Y - 400) / w)**2 / np.tanh(400 / w) / (w * 1e3)
u = G * DR * h / (RHO * FF) * dsdy * (np.exp(Z / h) - np.exp(-H / h))

fig, ax = plt.subplots(1, 2, figsize=(8, 3.6), gridspec_kw=dict(width_ratios=[1.7, 1]), sharey=True)
cm = LinearSegmentedColormap.from_list("w", ["#ffffff", RED])
c = ax[0].contourf(Y, Z / 1e3, u, levels=[.05, .1, .15, .2, .25, .3, .35], cmap=cm, alpha=.6)
ax[0].contour(Y, Z / 1e3, rho, levels=[27.2, 27.5, 27.7, 27.8], colors=BLUE, linewidths=1.2)
s0 = .5 * (1 + np.tanh(250 / w) / np.tanh(400 / w))      # labels at y = 650 km, on the contours
for lev in (27.2, 27.5, 27.7, 27.8):
    ax[0].text(650, h / 1e3 * np.log((27.9 - lev) / (.35 + DR * s0)), f"{lev}", color=BLUE, fontsize=8,
               ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1))
b = fig.colorbar(c, ax=ax[0], pad=.02, ticks=[.1, .2, .3])
b.set_label("speed (m/s)")
ax[0].set(xlabel="distance northwards (km)", ylabel="height (km)", yticks=[-4, -3, -2, -1, 0])
zz = -np.linspace(0, H, 41)
U = G * DR * h / (RHO * FF * W) * (np.exp(zz / h) - np.exp(-H / h))
T = W * G * DR * h / (RHO * FF * W) * (h * (np.exp(zz / h) - np.exp(-H / h)) - (zz + H) * np.exp(-H / h)) / 1e6
ax[1].plot(U * 1000, zz / 1e3, color=RED, label="speed (mm/s)")
ax[1].plot(T, zz / 1e3, color=INK, ls="--", label="transport (Sv)")
ax[1].set(xlabel="mm/s,  Sv", xlim=(0, 140), xticks=[0, 50, 100], ylim=(-4, 0))
ax[1].legend(loc="lower right", fontsize=8, frameon=False)
fig.tight_layout(w_pad=3)
print(U[0], T[0], u.max())
save(fig)
