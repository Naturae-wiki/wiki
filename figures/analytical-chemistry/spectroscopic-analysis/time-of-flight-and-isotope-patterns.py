"""Top: linear time-of-flight analyser. Ions of m/z 50, 100 and 200 start together with the same energy per charge;
their distances after the same time go as (m/z)^(-1/2).
Bottom: molecular-ion patterns of naphthalene, chlorobenzene, bromobenzene and dichlorobenzene from the natural isotope
abundances (C, H, Cl, Br; periodictable data), scaled to the tallest line of each.

Used by content/analytical-chemistry/spectroscopic-analysis/mass-spectrometry.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

ISO = {"H": {0: 0.999855, 1: 0.000145}, "C": {0: 0.9894, 1: 0.0106},
       "Cl": {0: 0.758, 2: 0.242}, "Br": {0: 0.5065, 2: 0.4935}}


def pattern(formula):
    d = {0: 1.0}
    for el, n in formula.items():
        for _ in range(n):
            e = {}
            for m, p in d.items():
                for k, a in ISO[el].items():
                    e[m + k] = e.get(m + k, 0) + p * a
            d = e
    top = max(d.values())
    return [100 * d.get(k, 0) / top for k in range(5)]


fig = Svg(660, 400)
# time of flight
fig.text(330, 20, "Time of flight: the light ions arrive first", 15, weight="bold")
fig.rect(30, 45, 80, 70, fill="#efe6d2")
fig.text(70, 76, "ion", 13)
fig.text(70, 93, "source", 13)
for x in (128, 146):
    fig.line(x, 45, x, 72, INK, 2.4)
    fig.line(x, 88, x, 115, INK, 2.4)
fig.text(137, 135, "voltage U", 13)
fig.rect(160, 45, 410, 70, stroke="#8a8278")
fig.text(365, 135, "drift tube of length L, no field", 13)
fig.rect(580, 45, 14, 70, fill=INK)
fig.text(594, 135, "detector", 13)
start, L = 146, 420
for mz, col, r in ((50, BLUE, 5), (100, GREEN, 7), (200, RED, 10)):
    x = start + L * (50 / mz) ** 0.5
    if mz == 50:
        x -= 8
    v = 46 * (50 / mz) ** 0.5
    fig.circle(x, 80, r, fill=col, stroke=col)
    fig.arrow(x - r - v, 80, x - r - 2, 80, col, 1.6)
    fig.text(x - 14, 64, f"m/z {mz}", 13, col)

# isotope patterns
fig.text(330, 172, "Isotope patterns of the molecular ion", 15, weight="bold")
base, h = 345, 125
cases = [("C_{10}H_8", 128, {"C": 10, "H": 8}, BLUE), ("C_6H_5Cl", 112, {"C": 6, "H": 5, "Cl": 1}, GREEN),
         ("C_6H_5Br", 156, {"C": 6, "H": 5, "Br": 1}, RED), ("C_6H_4Cl_2", 146, {"C": 6, "H": 4, "Cl": 2}, OCHRE)]
for i, (name, M, f, col) in enumerate(cases):
    x0 = 50 + 155 * i
    fig.line(x0 - 8, base, x0 + 122, base)
    fig.text(x0 + 57, 198, name, 15, col, weight="bold")
    for k, y in enumerate(pattern(f)):
        x = x0 + 8 + 25 * k
        fig.text(x, base + 18, str(M + k), 12.5)
        if y > 0.3:
            fig.line(x, base, x, base - h * y / 100, col, 5)
        if y > 0.95:
            fig.text(x, base - h * y / 100 - 5, f"{y:.0f}", 13)
fig.text(330, 390, "m/z (height relative to the tallest line, %)", 13)
fig.save(__file__)
