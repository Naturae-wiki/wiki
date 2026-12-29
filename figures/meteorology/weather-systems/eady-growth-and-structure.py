"""Eady model: growth rate against wavelength, and the structure of the fastest growing wave (computed)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

f, N, H, lam = 1.031e-4, 0.011, 9e3, 34 / 9e3
LR = N * H / f
fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.1))


def s(m):
    return np.sqrt(np.maximum(0, (1 / np.tanh(m / 2) - m / 2) * (m / 2 - np.tanh(m / 2))))


wl = np.r_[[0.1, 2513], 2520, 2560, 2620, np.linspace(2700, 10000, 24)]
g = s(2 * np.pi * LR / (wl * 1e3)) * f * lam / N * 86400
a.plot(wl, g, color=RED)
i = 2 * np.pi * LR / 1.6061 / 1e3
a.plot([i, i], [0, 0.948], ls=":", color=INK, lw=1.2)
a.text(i + 150, 0.32, "fastest:\n3760 km", fontsize=10)
a.text(250, 0.07, "no growth", fontsize=10)
a.set(xlabel="wavelength (km)", ylabel="growth rate (per day)", xlim=(0, 10000), ylim=(0, 1.1),
      xticks=[0, 5000, 10000], yticks=[0, 0.5, 1])

m = 1.6061
c = 0.5 + 1j * s(m) / m
z = np.linspace(0, 1, 13)
x = np.linspace(0, 2, 41)          # wavelengths
psi = np.cosh(m * z) - np.sinh(m * z) / (m * c)
th = m * np.sinh(m * z) - np.cosh(m * z) / c
X, Z = np.meshgrid(x, z)
E = np.exp(2j * np.pi * X)
F = (psi[:, None] * E).real
G = (th[:, None] * E).real
G /= abs(G).max()
b.contour(X, Z * 9, F, levels=[0.4], colors=[INK], linewidths=1.6)
b.contour(X, Z * 9, F, levels=[-0.4], colors=[INK], linewidths=1.6, linestyles="--")
b.contourf(X, Z * 9, G, levels=[0.4, 2], colors=[RED], alpha=0.28)


def crest(p, off):
    return (off - np.unwrap(np.angle(p)) / (2 * np.pi))


for off in (0.5, 1.5):
    b.plot(crest(psi, off), z * 9, color=BLUE, lw=2.2)
for xx, zz, t in [(0.5, 0.55, "L"), (1.5, 0.55, "L"), (1.0, 0.55, "H"), (0.25, 8.0, "L"), (1.25, 8.0, "L"), (0.75, 8.0, "H"), (1.75, 8.0, "H"), (0.62, 4.5, "warm"), (1.62, 4.5, "warm")]:
    b.text(xx, zz, t, ha="center", va="center", fontweight="normal" if t == "warm" else "bold", fontsize=9.5 if t == "warm" else 12,
           bbox=None if t == "warm" else dict(fc="white", ec="none", pad=1))
b.set(xlabel="distance eastwards (wavelengths)", ylabel="height (km)", xlim=(0, 2), ylim=(0, 9),
      xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 3, 6, 9])
fig.tight_layout()
save(fig)
