"""The Harvard sequence O B A F G K M on a logarithmic temperature axis, with the approximate
temperature range of each class (OpenStax Astronomy 2e, table of spectral classes) and the
absorption features that dominate it. Used by the page
stellar-astronomy/spectra-and-classification/harvard-spectral-classification."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

d = Diagram(760, 335)
x0, x1 = 60, 720
tmax, tmin = 40000, 2400          # hot on the left, as in the HR diagram


def X(t):
    return x0 + (x1 - x0) * (math.log10(tmax) - math.log10(t)) / (math.log10(tmax) - math.log10(tmin))


classes = [("O", 40000, 30000, "He II, He I", "weak H"),
           ("B", 30000, 10000, "He I", "strong H"),
           ("A", 10000, 7500, "H strongest", "weak Ca II"),
           ("F", 7500, 6000, "H, Ca II", "ionized metals"),
           ("G", 6000, 5200, "Ca II H and K", "neutral metals"),
           ("K", 5200, 3700, "neutral metals", "very weak H"),
           ("M", 3700, 2400, "TiO bands", "neutral metals")]
fills = [PALE["blue"], PALE["blue"], "#ffffff", PALE["grey"], PALE["ochre"], PALE["ochre"], PALE["red"]]
for (c, th, tc, f1, f2), fill in zip(classes, fills):
    a, b = X(th), X(tc)
    d.box(a, 70, b - a, 60, c, fill=fill, size=22, bold=True)
    k = "OBAFGKM".index(c)
    ty = 152 if k % 2 == 0 else 196
    d.line([((a + b) / 2, 130), ((a + b) / 2, ty - 10)], lw=1)
    d.text((a + b) / 2, ty, f1, size=12)
    d.text((a + b) / 2, ty + 16, f2, size=12)
# features under narrow F and G boxes would collide: shift them to two rows
y = 250
d.line([(x0, y), (x1, y)])
for t in (40000, 20000, 10000, 5000, 3000):
    d.line([(X(t), y), (X(t), y + 6)])
    d.text(X(t), y + 20, f"{t:,} K".replace(",", " "), size=12)
d.text((x0 + x1) / 2, y + 48, "effective temperature (logarithmic scale, hotter to the left)", size=13)
d.text((x0 + x1) / 2, 22, "Harvard spectral classes and the absorption features that dominate each", size=15, bold=True)
d.text(X(5772), 58, "Sun, G2", size=12)
d.save(__file__)
