"""Ekman spiral of the atmosphere (hodograph) and logarithmic wind profile over two surfaces."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

f = 2 * 7.292e-5 * np.sin(np.pi / 4)   # 45 degrees north
K, G = 5.0, 10.0                       # eddy viscosity m2/s, geostrophic wind m/s
d = np.sqrt(2 * K / f)


def wind(z):
    s = z / d
    return G * (1 - np.exp(-s) * np.cos(s)), G * np.exp(-s) * np.sin(s)


fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.9), gridspec_kw=dict(width_ratios=[1.5, 1]))
z = np.linspace(0, 1500, 55)
a.plot(*wind(z), color=INK, lw=1.8)
arrow(a, (0, 0), (G, 0), BLUE, lw=2)
a.text(5.2, -0.6, "geostrophic wind", color=BLUE, ha="center", fontsize=10)
for h, off in ((100, (-1.0, 0.25)), (200, (-0.6, 0.35)), (300, (0.1, 0.35)), (500, (0.3, 0.25))):
    u, v = wind(h)
    arrow(a, (0, 0), (u, v), RED, lw=1.2)
    a.plot(u, v, "o", color=INK, ms=4)
    a.text(u + off[0], v + off[1], f"{h} m", fontsize=10)
arrow(a, (0.4, 3.1), (0, 1.2), INK, lw=1.3)
a.text(0.65, 3.75, "towards low pressure", fontsize=10, va="center")
a.set(xlim=(-0.3, 11.5), ylim=(-1.1, 4.8), xlabel="along the isobars (m/s)",
      ylabel="across the isobars (m/s)", xticks=[0, 5, 10], yticks=[0, 2, 4])
a.set_aspect("equal")
a.set_title("Ekman spiral", fontsize=11)

u100 = 6.0 * np.log(100 / 0.03) / np.log(10 / 0.03)
for z0, c, ls, lab in ((0.03, BLUE, "-", "grassland"), (0.3, RED, "--", "suburb")):
    zz = np.geomspace(z0, 100, 30)
    b.plot(u100 * np.log(zz / z0) / np.log(100 / z0), zz, ls=ls, color=c, label=lab)
b.axhline(10, color=INK, lw=0.8, ls=":")
b.text(0.2, 12, "10 m", fontsize=10)
b.set(xlim=(0, 9), ylim=(0, 100), xlabel="wind speed (m/s)", ylabel="height (m)",
      xticks=[0, 3, 6, 9], yticks=[0, 50, 100])
b.legend(frameon=False, loc="upper left", fontsize=10)
b.set_title("Lowest 100 m", fontsize=11)
fig.tight_layout()
save(fig)
