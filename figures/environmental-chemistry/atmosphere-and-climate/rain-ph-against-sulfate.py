"""pH of rain water at 25 °C against the concentration of dissolved sulfuric acid, with and without an equal
concentration of nitric acid, in equilibrium with 420 ppm of CO2; from the charge balance.

Used by content/environmental-chemistry/atmosphere-and-climate/acid-rain.md
"""
import sys
from math import log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

CO2, KA1, KA2, KW = 0.034 * 420e-6 * 1.013, 4.3e-7, 1.2e-2, 1e-14  # mol/L; Ka of CO2(aq) and HSO4-


def ph(s, n):
    lo, hi = 1e-9, 1.0
    for _ in range(80):
        h = sqrt(lo * hi)
        if h > (KA1 * CO2 + KW) / h + n + s * (h + 2 * KA2) / (h + KA2):
            hi = h
        else:
            lo = h
    return -log10(h)


fig = Svg(660, 340)
X = lambda c: 80 + 520 * c / 50
Y = lambda p: 30 + 245 * (6 - p) / 2.5
for k in range(6):
    p = 6 - 0.5 * k
    fig.line(80, Y(p), 600, Y(p), "#cfc8bb", 0.9)
    fig.text(70, Y(p) + 5, f"{p:.1f}", 13, anchor="end")
for c in range(0, 51, 10):
    fig.line(X(c), 275, X(c), 280)
    fig.text(X(c), 297, str(c), 13)
fig.line(80, 275, 600, 275)
fig.line(80, Y(ph(0, 0)), 600, Y(ph(0, 0)), INK, 1.6, "2 5")
fig.text(400, Y(ph(0, 0)) + 20, "carbon dioxide only, pH 5.6", 14)
cs = [50 * (i / 70) ** 2 for i in range(71)]
fig.path([(X(c), Y(ph(c * 1e-6, 0))) for c in cs], BLUE, 2.5)
fig.path([(X(c), Y(ph(c * 1e-6, c * 1e-6))) for c in cs], RED, 2.5, "8 4")
fig.text(410, 172, "sulfuric acid", 14, BLUE)
fig.text(285, 250, "with as much nitric acid", 14, RED)
fig.text(340, 325, "dissolved sulfuric acid / (μmol/L)", 13)
fig.raw(f'<text transform="translate(24 152) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'pH of rain at 25 °C</text>')
if len(sys.argv) > 1:
    print([(c, round(ph(c * 1e-6, 0), 2), round(ph(c * 1e-6, c * 1e-6), 2)) for c in (0, 1, 5, 10, 20, 30, 50)])
fig.save(__file__)
