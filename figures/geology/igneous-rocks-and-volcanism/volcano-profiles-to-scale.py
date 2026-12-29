"""True-scale profiles of volcano types: large shield and stratovolcano; small shield, cinder cone and lava dome."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(2, 1, figsize=(7.6, 4.3), height_ratios=[1, 1.15])


def shield(width, height, x0):
    """Slope grows from the rim to 3/4 of the way in, then falls to zero at the summit."""
    u = np.linspace(0, 1, 13)
    s = np.where(u < 0.75, 0.044 + 0.176 * u, 0.176 * (1 - u) / 0.25)
    z = np.concatenate([[0], np.cumsum((s[1:] + s[:-1]) / 2 * np.diff(u))])
    z *= height / z[-1]
    x = np.concatenate([u - 1, (1 - u)[::-1][1:]]) * width / 2 + x0
    return x, np.concatenate([z, z[::-1][1:]])


x, z = shield(80, 4, 40)
a.fill_between(x, z, color=BLUE, alpha=0.3, lw=0)
a.plot(x, z, color=BLUE)
# concave cone: 32 degrees near the top, gentle foot
r = np.linspace(0.3, 9, 13)
h = 2.6 * np.exp(-(r - 0.3) / 4.6) - 2.6 * np.exp(-8.7 / 4.6)
h *= 2.5 / h[0]
xs = np.concatenate([100 - r[::-1], 100 + r])
zs = np.concatenate([h[::-1], h])
a.fill_between(xs, zs, color=RED, alpha=0.3, lw=0)
a.plot(xs, zs, color=RED)
a.text(40, 5.2, "large shield volcano", ha="center", color=BLUE)
a.text(98, 5.2, "stratovolcano", ha="center", color=RED)
a.set(xlim=(-2, 112), ylim=(0, 9), xlabel="distance (km)", yticks=[0, 4])
a.set_aspect("equal")
a.set_ylabel("height (km)")

x, z = shield(4.1, 0.34, 2.05)
b.fill_between(x, z, color=BLUE, alpha=0.3, lw=0)
b.plot(x, z, color=BLUE)
xc = np.array([-0.653, -0.1, 0, 0.1, 0.653]) + 5.2
zc = np.array([0, 0.424 * 0.98, 0.33, 0.424 * 0.98, 0])
b.fill_between(xc, zc, color=OCHRE, alpha=0.35, lw=0)
b.plot(xc, zc, color=OCHRE)
t = np.linspace(-1, 1, 13)
xd, zd = 6.75 + 0.4 * t, 0.25 * (1 - np.abs(t) ** 3.5)
b.fill_between(xd, zd, color=GREEN, alpha=0.35, lw=0)
b.plot(xd, zd, color=GREEN)
b.text(2.05, 0.44, "small shield volcano", ha="center", color=BLUE)
b.text(5.2, 0.5, "cinder cone", ha="center", color=OCHRE)
b.text(6.75, 0.35, "lava dome", ha="center", color=GREEN)
b.set(xlim=(-0.13, 7.4), ylim=(0, 0.75), xlabel="distance (km)", yticks=[0, 0.4])
b.set_aspect("equal")
b.set_ylabel("height (km)")
fig.tight_layout()
save(fig)
