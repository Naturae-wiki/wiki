"""Planck curve for 5772 K from 380 to 780 nm with the positions of the main Fraunhofer lines. Solid lines are
formed in the Sun, dashed ones in the Earth's atmosphere. Line depths are schematic.
Used by content/solar-physics/solar-atmosphere/solar-spectrum-and-fraunhofer-lines.md"""
import sys
from math import exp
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, OCHRE, PALE

d = Diagram(760, 330)
X0, Y0, W, H = 40, 270, 690, 190
A, B = 380, 780


def planck(w):
    return w**-5 / (exp(1.438777e7 / w / 5772) - 1) / (502**-5 / (exp(1.438777e7 / 502 / 5772) - 1))


def x(w):
    return X0 + (w - A) / (B - A) * W


pts = [(x(w), Y0 - H * planck(w)) for w in range(A, B + 1, 10)]
d.shapes.append(f'<path d="M{X0} {Y0} L' + " L".join("%.1f %.1f" % p for p in pts)
                + f' L{X0 + W} {Y0} Z" fill="{PALE["ochre"]}" stroke="{OCHRE}" stroke-width="2"/>')
d.line([(X0, Y0), (X0 + W, Y0)])
for w in range(400, 781, 50):
    d.line([(x(w), Y0), (x(w), Y0 + 5)])
    d.text(x(w), Y0 + 17, w, size=13)
d.text(X0 + W / 2, Y0 + 42, "wavelength (nm)", size=13)
LINES = [(393.366, "K", "Ca⁺", 0), (396.847, "H", "", 0), (410.175, "h", "Hδ", 0), (430.8, "G", "CH, Fe", 0),
         (486.134, "F", "Hβ", 0), (517.6, "b", "Mg", 0), (527.039, "E", "Fe", 0), (589.3, "D", "Na", 0),
         (656.281, "C", "Hα", 0), (686.719, "B", "O₂", 1), (759.370, "A", "O₂", 1)]
for w, name, el, air in LINES:
    dash = ' stroke-dasharray="5 4"' if air else ""
    d.shapes.append(f'<path d="M{x(w):.1f} {Y0} L{x(w):.1f} 66" stroke="{RED if air else INK}" stroke-width="2"{dash}/>')
    dx = {"K": -5, "H": 5, "b": -5, "E": 6}.get(name, 0)
    d.text(x(w) + dx, 54, name, size=15, bold=True, color=RED if air else INK)
    ex = {"K": 2, "h": 2, "b": -7, "E": 7}.get(name, 0)
    d.text(x(w) + ex, 34, el, size=13, color=RED if air else INK)
d.save(__file__)
