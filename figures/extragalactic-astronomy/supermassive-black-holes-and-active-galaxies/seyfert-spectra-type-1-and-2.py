"""Schematic spectra around H-beta of a type 1 and a type 2 Seyfert nucleus, and the polarized light of the latter.

Gaussian lines at 486.1, 495.9 and 500.7 nm. Widths at half maximum: 4000 km/s (broad), 500 km/s (narrow).
Strengths are illustrative, except the 1:3 ratio of the two [O III] lines.
Used by extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/seyfert-galaxies.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, RED, BLUE, GREEN, GREY

lam = np.concatenate([np.arange(470, 484, .5), np.arange(484, 503, .12), np.arange(503, 512.1, .5)])


def line(l0, fwhm, peak):
    s = l0 * fwhm / 299792 / 2.3548
    return peak * np.exp(-0.5 * ((lam - l0) / s) ** 2)


broad = line(486.1, 4000, .55)
narrow = line(486.1, 500, .2) + line(495.9, 500, .6) + line(500.7, 500, 1.8)
d = Diagram(720, 400)
rows = [("Type 1", .35 + broad + narrow, BLUE), ("Type 2", .15 + narrow, RED),
        ("Type 2, polarized light only", .35 + broad + .12 * narrow, GREEN)]
for k, (name, f, col) in enumerate(rows):
    y0 = 120 + 115 * k
    p = lambda l, v: (50 + (l - 470) / 42 * 640, y0 - v * 40)
    d.line([p(470, 0), p(512, 0)], color=GREY, lw=1)
    d.line([p(a, b) for a, b in zip(lam, f)], color=col, lw=1.8)
    d.text(55, y0 - 62, name, size=14, anchor="start", bold=True)
for v in range(470, 511, 10):
    x = 50 + (v - 470) / 42 * 640
    d.line([(x, 350), (x, 355)])
    d.text(x, 366, v, size=12)
d.text(370, 386, "rest wavelength (nm)", size=13)
d.text(50 + 16.1 / 42 * 640, 62, "H-beta", size=13)
d.text(50 + 25.9 / 42 * 640, 62, "[O III]", size=13)
d.text(50 + 32.2 / 42 * 640, 62, "[O III]", size=13, anchor="start")
d.save(__file__)
