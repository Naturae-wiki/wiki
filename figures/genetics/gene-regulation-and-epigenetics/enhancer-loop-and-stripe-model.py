"""An enhancer looped onto its promoter, and a model of a stripe made by combined factors.

Left: schematic. Right: illustrative model, position x from 0 (anterior) to 100 (posterior), all
concentrations in units of the half-binding value: activator A = 4 exp(-x/25), repressors R1 (front)
and R2 (middle) with sigmoid edges. Output = A^2/(1+A^2) / ((1+R1^4)(1+R2^4)).
Used by genetics/gene-regulation-and-epigenetics/transcription-factors-and-enhancers.
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

f = Svg(660, 350, font=13)
f.text(150, 24, "(a) A loop of DNA", 14, weight="bold")
# DNA from the enhancer (top) round the loop to the promoter (bottom)
f.raw(f'<path d="M20,122H190C330,122 330,276 190,276" fill="none" stroke="{INK}" stroke-width="3" transform="translate(0,0)"/>')
f.line(20, 276, 190, 276, INK, 3)
f.rect(50, 113, 110, 18, fill="#f0d9d3")
f.text(105, 56, "activators on the enhancer")
for x, s in ((72, "A"), (105, "B"), (138, "C")):
    f.circle(x, 98, 14, fill="#ffffff", stroke=RED)
    f.text(x, 103, s, weight="bold")
f.rect(60, 142, 90, 50, fill="#ffffff", stroke=GREEN, rx=20)
f.text(105, 164, "Mediator,")
f.text(105, 181, "coactivators")
f.rect(60, 202, 90, 62, fill="#ffffff", stroke=BLUE, rx=14)
f.text(105, 220, "general")
f.text(105, 236, "factors, RNA")
f.text(105, 252, "polymerase II")
f.rect(70, 267, 70, 18, fill="#e9dcc0")
f.text(118, 304, "promoter")
f.rect(20, 267, 38, 18, fill="#dfe7ee")
f.text(39, 304, "gene")
f.arrow(66, 322, 20, 322)
f.text(72, 327, "transcription", anchor="start")
f.text(236, 194, "often")
f.text(236, 211, "10^4 to")
f.text(236, 228, "10^6 bp")

A = lambda x: 4 * exp(-x / 25)
R1 = lambda x: 3 / (1 + exp((x - 27) / 2.5))
R2 = lambda x: 3 / (1 + exp((45 - x) / 2.5)) / (1 + exp((x - 68) / 3))
out = lambda x: A(x)**2 / (1 + A(x)**2) / ((1 + R1(x)**4) * (1 + R2(x)**4))
f.text(500, 24, "(b) A stripe from three factors", 14, weight="bold")
X = lambda x: 372 + 2.7 * x
def panel(y0, h, top, fs, ymax):
    f.line(372, y0, 642, y0)
    f.line(372, y0, 372, y0 - h)
    for v in top:
        f.line(368, y0 - h * v / ymax, 372, y0 - h * v / ymax)
        f.text(364, y0 - h * v / ymax + 5, f"{v:g}", anchor="end")
    for g, c, d, w in fs:
        f.path([(X(x), y0 - h * g(x) / ymax) for x in [k * 1.25 for k in range(81)]], c, w, d)
panel(178, 118, (0, 2, 4), ((A, GREEN, None, 2.2), (R1, RED, "7 4", 2), (R2, OCHRE, "2 4", 2.4)), 4)
f.text(372, 48, "concentration", anchor="start")
f.text(413, 82, "activator", color=GREEN, anchor="start")
f.text(384, 116, "R1", color=RED, anchor="start", weight="bold")
f.text(X(56), 82, "R2", color=OCHRE, weight="bold")
panel(306, 92, (0, 0.5), ((out, BLUE, None, 2.6),), 0.7)
f.text(372, 203, "enhancer output", anchor="start")
for x in (0, 50, 100):
    f.line(X(x), 306, X(x), 311)
    f.text(X(x), 326, str(x))
f.text(507, 344, "position from front to back (%)")
if __name__ == "__main__":
    f.save(__file__)
    m = max((out(k / 10), k / 10) for k in range(1001)); print(m)
    print([k / 10 for k in range(1001) if out(k / 10) > m[0] / 2][::1000000], [k/10 for k in range(1001) if out(k/10) > m[0]/2][-1], A(36), A(50), out(10), out(55), out(85))
