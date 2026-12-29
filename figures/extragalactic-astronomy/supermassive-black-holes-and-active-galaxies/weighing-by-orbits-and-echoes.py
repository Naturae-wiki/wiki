"""Two ways to weigh a black hole in another galaxy.

Left: rotation speed around the black hole of NGC 4258 (3.97e7 solar masses at 7.58 Mpc, published disc fit), compared
with a dark star cluster of the same mass (Plummer sphere of scale 0.1 pc); A and B mark the two radii of
the worked example. Right: simulated light curves. The continuum is a damped random walk; the line is the
continuum smoothed over delays 0 to 30 days (thin spherical shell of radius 15 light-days: uniform distribution of
delays), sampled once a day with 0.4 percent noise. The script prints the lag found from the centroid of the
cross-correlation above 80 percent of its peak.
Used by content/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/black-hole-mass-measurement.md.
"""
import sys
from math import radians, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE

G = 4.30091e-3                                # pc (km/s)^2 / solar mass
M, DIST = 3.97e7, 7.576e6
MAS = radians(1 / 3600) / 1000 * DIST         # pc per milliarcsecond

d = Diagram(740, 340)
f = d.axes(55, 280, 270, 235, [(x / 9, str(x)) for x in (0, 2, 4, 6, 8)], [(v / 2500, str(v)) for v in (0, 1000, 2000)])
d.text(55, 20, "Orbital speed (km/s)", anchor="start")
d.text(190, 318, "distance from the centre (mas)")
r = np.linspace(1.05, 9, 60)
d.line([f(a / 9, sqrt(G * M / (a * MAS)) / 2500) for a in r], color=RED, lw=2.4)
r = np.linspace(0, 9, 60)
b = 0.1
d.line([f(a / 9, sqrt(G * M * (a * MAS) ** 2 / ((a * MAS) ** 2 + b * b) ** 1.5) / 2500) for a in r], color=BLUE, dash="6 4", lw=2)
d.text(*f(2.2 / 9, 0.8), "black hole", size=13, color=RED, anchor="start")
d.text(*f(3.2 / 9, 0.12), "dark cluster (dashed)", size=13, color=BLUE, anchor="start")
for a, tag in ((3.9, "A"), (4.65, "B")):
    X, Y = f(a / 9, sqrt(G * M / (a * MAS)) / 2500)
    d.node(X, Y, "", r=4.5, fill="#ffffff", stroke=INK)
    d.text(X + 8, Y - 14, tag, size=13, bold=True)

rng = np.random.default_rng(3)
n, pad, tau = 200, 60, 120.0
c = np.zeros(n + pad)
for k in range(1, n + pad):
    c[k] = c[k - 1] * np.exp(-1 / tau) + 0.12 * np.sqrt(1 - np.exp(-2 / tau)) * rng.normal()
line = np.array([c[k - 30:k + 1].mean() for k in range(pad, n + pad)])
cont = c[pad:] + 0.004 * rng.normal(size=n)
line = line + 0.004 * rng.normal(size=n)
lags = np.arange(-20, 61)


def corr(lag):
    a, e = (cont[:n - lag], line[lag:]) if lag >= 0 else (cont[-lag:], line[:n + lag])
    return np.corrcoef(a, e)[0, 1]


cc = np.array([corr(int(k)) for k in lags])
peak = int(cc.argmax())
i = j = peak
while i > 0 and cc[i - 1] > 0.8 * cc.max():
    i -= 1
while j < len(cc) - 1 and cc[j + 1] > 0.8 * cc.max():
    j += 1
w = slice(i, j + 1)
print("centroid lag %.1f days, peak %d days, r = %.2f" % ((lags[w] * cc[w]).sum() / cc[w].sum(), lags[peak], cc.max()))

g = d.axes(420, 280, 300, 235, [(t / 200, str(t)) for t in (0, 50, 100, 150, 200)], [])
d.text(420, 20, "Brightness (simulated)", anchor="start")
d.text(570, 318, "days")
lo, hi = min(cont.min(), line.min()), max(cont.max(), line.max())
d.line([g(t / 200, 0.52 + 0.44 * (q - lo) / (hi - lo)) for t, q in zip(range(0, n, 2), cont[::2])], color=INK, lw=1.6)
d.line([g(t / 200, 0.03 + 0.44 * (q - lo) / (hi - lo)) for t, q in zip(range(0, n, 2), line[::2])], color=RED, lw=1.6, dash=None)
for s, k0, col in ((cont, 0.52, INK), (line, 0.03, RED)):
    t = int(np.convolve(s, np.ones(5) / 5, "same")[5:-5].argmax()) + 5
    print("maximum at day", t)
d.text(*g(0.04, 0.9), "continuum", size=13, anchor="start")
d.text(*g(0.04, 0.33), "emission line", size=13, color=RED, anchor="start")
d.save(__file__)
