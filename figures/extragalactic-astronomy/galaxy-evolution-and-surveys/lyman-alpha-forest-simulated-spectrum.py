"""Simulated spectrum of a quasar at redshift 3.2 with its Lyman-alpha forest, whole and enlarged.

A random lognormal gas density along the line of sight gives the optical depth in photoionization
equilibrium, tau ~ density**(2 - 0.7*(gamma - 1)) * (1 + z)**6 / H(z). It is blurred with a thermal
width of 15.6 km/s and scaled so that the mean transmission at z = 2.9-3.1 is the measured 0.71.
The size of the density fluctuations is an illustrative choice.
Used by extragalactic-astronomy/galaxy-evolution-and-surveys/lyman-alpha-forest-and-intergalactic-medium.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

LYA, LYB, ZQ, C = 121.567, 102.572, 3.2, 299792.458
hubble = lambda z: 67.4 * np.sqrt(0.31 * (1 + z) ** 3 + 0.69)

# uniform grid in velocity (3 km/s), i.e. in ln(wavelength)
lam = np.exp(np.arange(np.log(425), np.log(530), 3 / C))
z = lam / LYA - 1
rng = np.random.default_rng(7)
kms = 2 * np.pi * np.fft.rfftfreq(len(lam), 3.0)            # wavenumber in s/km
power = 1 / (1 + (kms * 100) ** 2) * np.exp(-(kms * 12) ** 2)   # correlated over about 100 km/s
g = np.fft.irfft(np.fft.rfft(rng.normal(size=len(lam))) * np.sqrt(power), len(lam))
g *= 1.4 / g.std()
density = np.exp(g - 0.5 * 1.4 ** 2)
shape = density ** (2 - 0.7 * 0.225) * (1 + z) ** 6 / hubble(z)
v = np.arange(-60, 61, 3)
kernel = np.exp(-(v / 15.6) ** 2)
shape = np.convolve(shape, kernel / kernel.sum(), "same")
sel = abs(z - 3) < 0.1
lo, hi = 1e-9, 1e3
for _ in range(80):
    mid = np.sqrt(lo * hi)
    lo, hi = (mid, hi) if np.exp(-mid * shape[sel]).mean() > 0.7105 else (lo, mid)
flux = np.where(z < ZQ, np.exp(-lo * shape), 1.0)
cont = (lam / 500) ** -0.5 * (1 + 1.6 * np.exp(-0.5 * ((lam - LYA * (1 + ZQ)) / 4.5) ** 2))

d = Diagram(720, 520)
L0, L1 = 432, 525
top = d.axes(60, 225, 630, 180, [((w - L0) / (L1 - L0), str(w)) for w in range(440, 530, 20)],
             [(0, "0"), (1 / 2.8, "1"), (2 / 2.8, "2")], "observed wavelength (nm)", "Brightness (relative)")
edges = np.linspace(L0, L1, 631)
i = np.digitize(lam, edges)
mean = [(flux * cont)[i == k].mean() for k in range(1, 631)]
d.line([top((k + 0.5) / 630, m / 2.8) for k, m in enumerate(mean)], color=BLUE, lw=1)
w = np.linspace(L0, L1, 120)
cw = np.interp(w, lam, cont)
d.line([top((a - L0) / (L1 - L0), b / 2.8) for a, b in zip(w, cw)], color=RED, lw=1.5, dash="5 4")
d.text(545, 52, "Lyman-alpha emission of the quasar", size=13, anchor="end")
d.line([(549, 53), (578, 60)], color=GREY, lw=1)
d.text(270, 105, "Lyman-alpha forest", size=14, bold=True)
d.text(645, 190, "no forest", size=13)
Z0, Z1 = 479, 482
x0, x1 = top((Z0 - L0) / (L1 - L0), 0)[0], top((Z1 - L0) / (L1 - L0), 0)[0]
d.box(x0, 128, x1 - x0, 97, stroke=INK, lw=1.2)

bot = d.axes(60, 475, 630, 150, [((a - Z0) / (Z1 - Z0), f"{a:.1f}") for a in np.arange(479, 482.1, 0.5)],
             [(0, "0"), (0.5 / 1.1, "0.5"), (1 / 1.1, "1")], "observed wavelength (nm)",
             "Transmitted fraction, boxed interval enlarged")
s = (lam >= Z0) & (lam <= Z1)
d.line([bot((a - Z0) / (Z1 - Z0), f / 1.1) for a, f in zip(lam[s][::1], flux[s][::1])], color=BLUE, lw=1.6)
d.line([bot(0, 1 / 1.1), bot(1, 1 / 1.1)], color=RED, dash="5 4")
d.save(__file__)
