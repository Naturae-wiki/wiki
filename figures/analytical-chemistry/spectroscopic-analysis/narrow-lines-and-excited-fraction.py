"""Left: a hollow-cathode line (Gaussian, full width 1 pm) inside the absorption line of atoms in a flame (3 pm); the
monochromator passes 0.2 nm or more, far beyond the width of the panel.
Right: N*/N0 = (g*/g0) exp(-hc/(lambda k T)) for the resonance lines of Cs, Na, Ca and Zn (g ratio 2, 2, 3, 3).

Used by content/analytical-chemistry/spectroscopic-analysis/atomic-absorption-and-emission-analysis.md
"""
import sys
from math import exp, log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 345)


def ylabel(x, y, s):
    fig.raw(f'<text transform="translate({x} {y}) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">{s}</text>')


# line profiles
x0, y0, w, h = 40, 280, 240, 225
fig.text(160, 22, "A lamp line inside the absorption line", 15, weight="bold")


def f(d, a):
    return x0 + w * (d + 5) / 10, y0 - h * a / 1.15


fig.rect(x0, y0 - h, w, h, fill="#f4ecd9", stroke="none")
fig.text(x0 + 6, y0 - h + 17, "passed by the monochromator", 13, INK, "start")
fig.line(x0, y0, x0 + w, y0)
D = [-5 + i / 8 for i in range(81)]
fig.path([f(d, exp(-4 * log(2) * (d / 3) ** 2)) for d in D], BLUE, 2.6, "8 4")
fig.path([f(d, exp(-4 * log(2) * d * d)) for d in D], RED, 2.4)
for d in (-4, -2, 0, 2, 4):
    fig.line(f(d, 0)[0], y0, f(d, 0)[0], y0 + 5)
    fig.text(f(d, 0)[0], y0 + 20, f"{d}".replace("-", "−"), 13)
fig.text(x0 + w / 2, y0 + 40, "distance from line centre / pm", 13)
ylabel(28, y0 - h / 2, "relative intensity or absorption")
fig.text(*f(1.75, 0.62), "atoms in", 13, BLUE, "start")
fig.text(*f(1.95, 0.54), "the flame", 13, BLUE, "start")
fig.text(*f(-1.3, 0.72), "lamp", 13, RED, "end")

# excited fraction
x1, w1 = 385, 235
fig.text(495, 22, "Fraction of atoms excited", 15, weight="bold")


def g(T, e):
    return x1 + w1 * (T - 2000) / 6000, y0 + h * e / 12


for a, b, s, c in ((2300, 3000, "flame", "#efe6d2"), (6000, 8000, "plasma", "#e6e4dc")):
    p, q = g(a, 0), g(b, -12)
    fig.rect(p[0], y0 - h, q[0] - p[0], h, fill=c, stroke="none")
    fig.text((p[0] + q[0]) / 2, y0 - h - 6, s, 13)
fig.line(x1, y0, x1 + w1, y0)
fig.line(x1, y0, x1, y0 - h)
for T in range(2000, 8001, 2000):
    fig.line(g(T, 0)[0], y0, g(T, 0)[0], y0 + 5)
    fig.text(g(T, 0)[0], y0 + 20, str(T), 13)


def k(T, e):  # e from -12 to 0, top is 0
    return g(T, 0)[0], y0 - h * (e + 12) / 12


for e in range(-12, 1, 3):
    fig.line(x1 - 5, k(0, e)[1], x1, k(0, e)[1])
    fig.text(x1 - 8, k(0, e)[1] + 5, f"10^{{−{-e}}}" if e else "1", 13, anchor="end")
ylabel(338, y0 - h / 2, "N* / N (ground state)")
fig.text(x1 + w1 / 2, y0 + 40, "temperature / K", 13)
C = 6.62607015e-34 * 299792458 / 1.380649e-23 * 1e9
for lam, r, col, dash in ((852.1, 2, GREEN, "2 4"), (589.0, 2, OCHRE, None),
                                  (422.7, 3, BLUE, "8 4"), (213.9, 3, RED, "10 3 2 3")):
    pts = [(T, log10(r * exp(-C / (lam * T)))) for T in range(2000, 8001, 100)]
    fig.path([k(T, e) for T, e in pts if e >= -12], col, 2.3, dash)
for T, lam, r, s, col in ((5300, 852.1, 2, "Cs", GREEN), (3350, 589.0, 2, "Na", OCHRE), (4900, 422.7, 3, "Ca", BLUE),
                          (4600, 213.9, 3, "Zn", RED)):
    x, y = k(T, log10(r * exp(-C / (lam * T))))
    fig.text(x, y + 5, s, 14, col, weight="bold", box=True)
fig.save(__file__)
