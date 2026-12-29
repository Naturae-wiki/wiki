"""Left: 21 cm line profile computed for a model rotating gas disc seen at two inclinations. Right: the I-band
Tully-Fisher relation M = -21.39 - 8.81 (log W - 2.5) with nine nearby galaxies whose distances come from blue
supergiants (Table 1 of Kudritzki et al. 2025, arXiv 2510.20652, CC BY 4.0).
Used by content/extragalactic-astronomy/distances-and-scaling-relations/tully-fisher-relation.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import numpy as np

d = Diagram(780, 420)
# model disc: constant gas surface density to r = 1, V = 200 tanh(r / 0.15) km/s, velocity dispersion 10 km/s
r, phi = np.meshgrid((np.arange(300) + .5) / 300, (np.arange(720) + .5) * np.pi / 360)
v = np.linspace(-300, 300, 76)
def profile(inc):
    los = 200 * np.tanh(r / .15) * np.cos(phi) * np.sin(np.radians(inc))
    h, e = np.histogram(los, bins=np.linspace(-300, 300, 301), weights=r)
    c = (e[1:] + e[:-1]) / 2
    p = (h[None, :] * np.exp(-.5 * ((v[:, None] - c[None, :]) / 10)**2)).sum(1)
    return p / p.sum()
a, b = profile(80), profile(30)
top = max(a.max(), b.max()) * 1.18
A = d.axes(40, 350, 290, 290, [((x + 300) / 600, str(x).replace("-", "−")) for x in (-300, -150, 0, 150, 300)], [],
           "velocity from the galaxy's centre (km/s)", "21 cm flux")
d.line([A((x + 300) / 600, y / top) for x, y in zip(v, b)], RED, 2, dash="6 4")
d.line([A((x + 300) / 600, y / top) for x, y in zip(v, a)], BLUE, 2.5)
w = 200 * np.sin(np.radians(80))
y0 = A(0, .07)[1]
x0, x1 = A((300 - w) / 600, 0)[0], A((300 + w) / 600, 0)[0]
d.line([((x0 + x1) / 2, y0), (x0, y0)], INK, 1.3, arrow=True)
d.line([((x0 + x1) / 2, y0), (x1, y0)], INK, 1.3, arrow=True)
d.text((x0 + x1) / 2, y0 - 12, "width 2V sin i", 13)
d.text(325, 180, "i = 80°", 13, BLUE, "end")
d.text(185, 85, "i = 30°", 13, RED)

G = [("NGC 55", 2.221, .041, 6.88, .22, 26.84, .07), ("M31", 2.722, .020, 1.34, .30, 24.55, .07),
     ("NGC 300", 2.290, .076, 7.28, .18, 26.34, .06), ("M33", 2.336, .058, 4.74, .19, 24.96, .05),
     ("NGC 2403", 2.417, .047, 7.11, .20, 27.38, .08), ("M81", 2.686, .035, 5.20, .23, 27.73, .04),
     ("NGC 3621", 2.465, .039, 8.01, .22, 28.96, .14), ("NGC 4258", 2.647, .028, 6.84, .25, 29.49, .07),
     ("NGC 3109", 2.041, .057, 9.15, .18, 25.59, .04)]
X = lambda q: (q - 1.95) / .9
Y = lambda m: (-15.5 - m) / 8.5
B = d.axes(440, 350, 310, 290, [(X(np.log10(k)), str(k)) for k in (100, 200, 300, 400, 600)],
           [(Y(m), f"−{-m}") for m in (-16, -18, -20, -22, -24)], "corrected width W (km/s, log scale)", "absolute magnitude in I")
f = lambda q: -21.39 - 8.81 * (q - 2.5)
d.line([B(X(q), Y(f(q))) for q in (1.98, 2.78)], INK, 2)
for s in (-.4, .4):
    d.line([B(X(q), Y(f(q) + s)) for q in (1.98, 2.78)], GREY, 1, dash="3 4")
off = {"NGC 55": (-12, -13, "end"), "M31": (12, 7, "start"), "NGC 300": (14, 16, "start"), "M33": (-14, -13, "end"),
       "NGC 2403": (12, 16, "start"), "M81": (12, 16, "start"), "NGC 3621": (-14, -14, "end"), "NGC 4258": (-14, -12, "end"),
       "NGC 3109": (28, 2, "start")}
for n, q, dq, m, dm, mu, dmu in G:
    M, dM = m - mu, np.hypot(dm, dmu)
    x, y = B(X(q), Y(M))
    d.line([B(X(q - dq), Y(M)), B(X(q + dq), Y(M))], BLUE, 1.2)
    d.line([B(X(q), Y(M - dM)), B(X(q), Y(M + dM))], BLUE, 1.2)
    d.node(x, y, r=4, fill="#ffffff" if n == "NGC 3109" else BLUE, stroke=BLUE)
    dx, dy, an = off[n]
    d.text(x + dx, y + dy, n, 12, INK, an)
    print(n, round(M, 2), "line", round(f(q), 2), "resid", round(M - f(q), 2))
d.save(__file__)
