"""Top left: section of a simple sponge with the water path. Top right: water speed against total
cross-section in a small leuconoid sponge, from continuity (speed x area constant) and the three
published speeds. Bottom: polyp and medusa as two arrangements of the same two layers.
Used by zoology/animal-diversity/sponges-and-cnidarians."""
import sys
from math import cos, log10, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

V = {"osculum": 85.0, "entry canals": 60 / 60, "chambers": 36 / 3600}  # mm/s
AREA = {k: V["osculum"] / v for k, v in V.items()}  # relative to the osculum
Q = V["osculum"] * pi * 1.0 ** 2  # mm3/s for an assumed osculum 2 mm wide
litres = Q * 86400 / 1e6
body = pi * 0.5 ** 2 * 10  # cm3, cylinder 10 cm x 1 cm
print("relative areas", AREA, "Q", Q, "mm3/s", litres, "L/day; body", body, "cm3;",
      litres * 1000 / body, "volumes/day; one per", body * 1000 / Q, "s")
print("bacteria/day", litres * 1e3 * 1e6 * 0.8)
print("30 um crossed in", 0.03 / V["chambers"], "s and", 0.03 / V["osculum"] * 1e3, "ms")
g, d = 9.81, 10e-6
print("sting at 40000 g: t", (2 * d / (4e4 * g)) ** .5, "s v", (2 * d * 4e4 * g) ** .5,
      "| in 700 ns: a/g", 2 * d / (7e-7) ** 2 / g, "v", 2 * d / 7e-7)

fig = Svg(660, 590, font=13)
fig.text(150, 22, "Simple sponge, cut lengthwise", weight="bold")
# walls: outer pinacocytes, inner choanocytes, with gaps (pores)
for s in (-1, 1):
    for y0 in (75, 125, 175):
        xo, xi = 150 + s * 62, 150 + s * 34
        fig.rect(min(xo, xi), y0, 28, 36, fill="#e6cfa3", stroke=OCHRE)
        fig.line(xi, y0, xi, y0 + 36, GREEN, 5)
    for y0 in (118, 168):
        fig.arrow(150 + s * 88, y0, 150 + s * 20, y0, BLUE)
fig.rect(88, 225, 124, 18, fill="#e6cfa3", stroke=OCHRE)
fig.arrow(150, 215, 150, 42, BLUE, 2.4)
fig.text(164, 58, "osculum", anchor="start")
fig.text(56, 122, "pore", anchor="end")
fig.line(212, 92, 226, 80, width=1)
fig.text(229, 78, "mesohyl", anchor="start")
fig.line(186, 200, 226, 212, width=1)
fig.text(229, 217, "choanocytes", anchor="start")

# continuity graph
X0, Y0, W, H = 400, 215, 235, 165
X = lambda a: X0 + (log10(a) + .5) / 5 * W
Y = lambda v: Y0 - (log10(v) + 3) / 5.5 * H
fig.text(517, 22, "Speed falls as total area grows", weight="bold")
fig.line(X0, Y0, X0 + W, Y0)
fig.line(X0, Y0, X0, Y0 - H)
for e, l in ((0, "1"), (1, "10"), (2, "100"), (3, "1000"), (4, "10^4")):
    fig.line(X(10 ** e), Y0, X(10 ** e), Y0 + 4)
    fig.text(X(10 ** e), Y0 + 19, l)
for e, l in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100")):
    fig.line(X0 - 4, Y(10 ** e), X0, Y(10 ** e))
    fig.text(X0 - 7, Y(10 ** e) + 4, l, anchor="end")
fig.text(517, 252, "total area / area of osculum")
fig.text(X0 - 5, 42, "mm/s", anchor="end")
fig.path([(X(a), Y(85 / a)) for a in (0.7, 15000)], BLUE)
for k, dx, dy, an in (("osculum", 10, 0, "start"), ("entry canals", 10, -4, "start"), ("chambers", -12, 8, "end")):
    fig.circle(X(AREA[k]), Y(V[k]), 5, fill=RED)
    fig.text(X(AREA[k]) + dx, Y(V[k]) + dy + 2, k, anchor=an)
fig.line(12, 268, 648, 268, width=0.8)

# polyp and medusa: ectoderm (blue), mesoglea (pale), endoderm (green)
GEL = "#dfe6e4"


def shape(outer, inner):
    fig.path(outer + inner[::-1], INK, 0.5, fill=GEL, close=True)
    fig.path(outer, BLUE, 3.5)
    fig.path(inner, GREEN, 3.5, dash="7 3")


fig.text(165, 292, "Polyp", weight="bold")
shape([(140, 370), (118, 370), (118, 520), (212, 520), (212, 370), (190, 370)],
      [(140, 382), (131, 382), (131, 507), (199, 507), (199, 382), (190, 382)])
for x0, x1, x2 in ((120, 92, 78), (130, 112, 104), (200, 218, 226), (210, 238, 252)):
    fig.raw(f'<path d="M{x0},368Q{x1},350 {x2},318" fill="none" stroke="{BLUE}" stroke-width="3.5"/>')
fig.text(165, 362, "mouth")
fig.text(165, 445, "cavity")
fig.text(165, 540, "attached to the ground")

fig.text(470, 292, "Medusa", weight="bold")
cx, cy = 470, 430
arc = lambda rx, ry, y0, a, b: [(cx + rx * cos(t), y0 - ry * sin(t))
                                for t in [a + (b - a) * i / 20 for i in range(21)]]
under = arc(108, 58, cy, 0, pi)
gap = [p for p in under]
fig.path(arc(115, 112, cy, 0, pi) + arc(108, 50, cy, pi, 0), INK, 0.5, fill=GEL, close=True)
fig.path(arc(115, 112, cy, 0, pi), BLUE, 3.5)
left = [p for p in arc(108, 50, cy, 0, pi) if p[0] < cx - 14]
right = [p for p in arc(108, 50, cy, 0, pi) if p[0] > cx + 14]
fig.path(right + [(cx + 14, 420)], BLUE, 3.5)
fig.path([(cx - 14, 420)] + left, BLUE, 3.5)
fig.path([(cx - 7, 420), (cx - 7, 374), (cx - 60, 377), (cx - 60, 367), (cx, 354), (cx + 60, 367),
          (cx + 60, 377), (cx + 7, 374), (cx + 7, 420)], GREEN, 3.5, dash="7 3", fill="#fbf8f2")
for x in (362, 385, 555, 578):
    fig.raw(f'<path d="M{x},{432 if x in (362, 578) else 408}q8,30 -4,58t4,46" fill="none" stroke="{BLUE}" stroke-width="3"/>')
fig.text(cx, 438, "mouth")
fig.text(cx, 343, "jelly")
fig.text(cx, 540, "swims freely")
fig.line(20, 570, 46, 570, BLUE, 3.5)
fig.text(53, 575, "epidermis (ectoderm)", anchor="start")
fig.line(222, 570, 250, 570, GREEN, 3.5, "7 3")
fig.text(257, 575, "gastrodermis (endoderm)", anchor="start")
fig.rect(450, 562, 26, 15, fill=GEL, width=0.8)
fig.text(483, 575, "mesoglea (jelly)", anchor="start")
fig.save(__file__)
