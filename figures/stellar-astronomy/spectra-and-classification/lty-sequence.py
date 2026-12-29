"""The cool end of the spectral sequence, M, L, T and Y, on a logarithmic temperature axis, with
the temperature range of each class (OpenStax Astronomy 2e), the absorbers that define it and the
wavelength of peak blackbody emission computed from Wien's law. Used by the page
stellar-astronomy/spectra-and-classification/spectral-types-l-t-and-y."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

d = Diagram(760, 330)
x0, x1 = 50, 720
tmax, tmin = 3700, 250


def X(t):
    return x0 + (x1 - x0) * (math.log10(tmax) - math.log10(t)) / (math.log10(tmax) - math.log10(tmin))


d.text(380, 22, "Spectral classes of the coolest stars and brown dwarfs", size=15, bold=True)
classes = [("M", 3700, 2400, PALE["red"], ["TiO bands", "neutral metals"]),
           ("L", 2400, 1300, PALE["ochre"], ["metal hydrides, alkali", "metals, H2O, CO, dust"]),
           ("T", 1300, 700, PALE["blue"], ["strong CH4 bands", "H2O bands"]),
           ("Y", 700, 250, PALE["green"], ["NH3 appears", "CH4, H2O"])]
for c, th, tc, fill, feats in classes:
    a, b = X(th), X(tc)
    d.box(a, 50, b - a, 56, c, fill=fill, size=22, bold=True)
    d.line([((a + b) / 2, 106), ((a + b) / 2, 124)], lw=1)
    for i, f in enumerate(feats):
        d.text((a + b) / 2, 136 + 17 * i, f, size=12)
d.text(X(2400), 185, "dust condenses: TiO lost", size=12, color=GREY)
d.line([(X(2400), 106), (X(2400), 175)], dash="3 3", color=GREY, lw=1)
y = 230
d.line([(x0, y), (x1, y)])
for t in (3000, 2000, 1500, 1000, 700, 500, 300):
    d.line([(X(t), y), (X(t), y + 6)])
    d.text(X(t), y + 18, f"{t}", size=12)
    lam = 2.898e-3 / t * 1e6
    d.text(X(t), y + 52, f"{lam:.1f}", size=12)
d.text(380, y + 34, "effective temperature (K)", size=13)
d.text(380, y + 72, "wavelength of peak emission from Wien's law (micrometres)", size=13)
d.save(__file__)
