import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g = 9.81


def wavenumber(T, h):
    """Solve omega^2 = g k tanh(k h) by Newton steps on y = k h."""
    m = (2 * np.pi / T)**2 * h / g
    y = m / np.sqrt(np.tanh(m))
    for _ in range(8):
        t = np.tanh(y)
        y = y - (y * t - m) / (t + y * (1 - t**2))
    return y / h


T = 12.0
L0 = g * T**2 / (2 * np.pi)
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.1), layout="constrained")
x = np.concatenate([np.linspace(0.003, 0.05, 30), np.linspace(0.055, 0.5, 30)])
k = wavenumber(T, x * L0)
cg = 0.5 * (2 * np.pi / T / k) * (1 + 2 * k * x * L0 / np.sinh(2 * k * x * L0))
a.plot(x, np.sqrt(g * T / (4 * np.pi) / cg), color=BLUE, label="linear theory")
s = x[x < 0.06]
a.plot(s, (8 * np.pi * s)**-0.25, color=RED, ls="--", lw=1.4, label=r"$h^{-1/4}$ law")
a.axhline(1, color=INK, lw=0.6)
a.set(xlabel=r"depth / deep-water wavelength, $h/\lambda_0$", ylabel=r"$H/H_0$", xlim=(0, 0.5), ylim=(0.8, 2))
a.legend(frameon=False)

# rays over an idealised sea bed: depth = s (x - A cos(2 pi y / W) exp(-x / D)), x offshore, y along shore (m)
sl, A, W, D = 0.02, 250.0, 2000.0, 1500.0


def depth(x, y):
    return sl * (x - A * np.cos(2 * np.pi * y / W) * np.exp(-x / D))


def speed(x, y):
    return 2 * np.pi / T / wavenumber(T, depth(x, y))


yy = np.linspace(-1500, 1500, 41)


def contour(d):
    xx = np.full_like(yy, d / sl + 100)
    for _ in range(60):
        xx = d / sl + A * np.cos(2 * np.pi * yy / W) * np.exp(-xx / D)
    return xx


shore = contour(0.0)
b.fill_between(yy, -600, shore, color=OCHRE, alpha=0.35, lw=0)
b.plot(yy, shore, color=INK, lw=1.4)
for d in (10, 30):
    b.plot(yy, contour(d), color=INK, lw=0.6)
    b.text(1480, contour(d)[-1] + 35, f"{d} m", ha="right", fontsize=8)
ds, e = 10.0, 1.0
for y0 in np.arange(-1500, 1501, 150.0):
    x, y, th, px, py = 2600.0, y0, np.pi, [2600.0], [y0]
    while depth(x, y) > 3.3:
        c = speed(x, y)
        cx = (speed(x + e, y) - speed(x - e, y)) / (2 * e)
        cy = (speed(x, y + e) - speed(x, y - e)) / (2 * e)
        th += ds / c * (np.sin(th) * cx - np.cos(th) * cy)
        x += ds * np.cos(th)
        y += ds * np.sin(th)
        px.append(x)
        py.append(y)
    b.plot(np.round(py[::25] + [py[-1]], 1), np.round(px[::25] + [px[-1]], 1), color=BLUE, lw=1)
b.text(0, -200, "headland", ha="center")
b.text(-1000, -520, "bay", ha="center")
b.text(1000, -520, "bay", ha="center")
b.set_xticks([-1000, 0, 1000])
b.set_yticks([0, 1000, 2000])
b.set(xlim=(-1500, 1500), ylim=(-600, 2600), xlabel="along the coast (m)", ylabel="offshore (m)")
save(fig)
