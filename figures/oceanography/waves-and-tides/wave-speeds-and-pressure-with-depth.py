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


fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
T = 12.0
L0 = g * T**2 / (2 * np.pi)
x = np.concatenate([np.linspace(0.0005, 0.1, 40), np.linspace(0.11, 0.6, 30)])
k = wavenumber(T, x * L0)
c = 2 * np.pi / T / k
n = 0.5 * (1 + 2 * k * x * L0 / np.sinh(2 * k * x * L0))
c0 = L0 / T
a.plot(x, c / c0, color=BLUE, label="crests, $c$")
a.plot(x, 2 * n * c / c0 / 2, color=RED, label=r"group, $c_\mathrm{g}$")
s = x[x < 0.13]
a.plot(s, np.sqrt(g * s * L0) / c0, color=INK, ls="--", lw=1, label=r"$\sqrt{gh}$")
a.set(xlabel=r"depth / deep-water wavelength, $h/\lambda_0$", ylabel=r"speed / $c_0$", xlim=(0, 0.6), ylim=(0, 1.12))
a.legend(loc="lower right", frameon=False)

h = 15.0
z = np.linspace(-h, 0, 40)
for T, col in ((12, RED), (8, OCHRE), (5, BLUE), (3, GREEN)):
    k = wavenumber(T, h)
    b.plot(np.cosh(k * (z + h)) / np.cosh(k * h), z, color=col)
    b.text(1 / np.cosh(k * h) + 0.02, -14.6, f"{T} s", color=col)
b.set(xlabel="pressure swing / value at the surface", ylabel="height $z$ (m)", xlim=(0, 1.02), ylim=(-15, 0))
save(fig)
