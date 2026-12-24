"""Top: unit cells of the four simple ionic structures (oblique view, ions not to scale).
Bottom: electrostatic energy of three structures of formula MX for hard spheres, against the
radius ratio; flat parts are where the anions touch each other.
Used by content/inorganic-chemistry/solid-state-chemistry/ionic-crystal-structures.md"""
import sys
from itertools import product
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE, PAPER

fig = Svg(660, 510)
L = 84


def proj(p, x0, y0):                      # p = (right, back, up) in cell edges
    return x0 + L * (p[0] + 0.42 * p[1]), y0 - L * (p[2] + 0.27 * p[1])


def segments(pairs, x0, y0, style):       # many straight lines in one path, to keep the file small
    d = "".join("M%.0f %.0fL%.0f %.0f" % (*proj(p, x0, y0), *proj(q, x0, y0)) for p, q in pairs)
    fig.raw(f'<path d="{d}" fill="none" {style}/>')


def cell(x0, y0, big, small, bonds):
    c = list(product((0, 1), repeat=3))
    edges = [(p, q) for i, p in enumerate(c) for q in c[i + 1:] if sum(a != b for a, b in zip(p, q)) == 1]
    segments([e for e in edges if (0, 1, 0) not in e], x0, y0, f'stroke="{INK}"')
    segments([e for e in edges if (0, 1, 0) in e], x0, y0, f'stroke="{INK}" stroke-dasharray="3 3"')
    segments(bonds, x0, y0, f'stroke="{OCHRE}" stroke-width="1.8"')
    fig.raw(f'<g fill="{PAPER}" stroke="{INK}" stroke-width="1.4">')
    for p, kind in sorted([(p, 1) for p in big] + [(p, 0) for p in small], key=lambda t: -t[0][1]):
        x, y = proj(p, x0, y0)
        fig.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{7 if kind else 5}"' + ('/>' if kind else f' fill="{BLUE}" stroke="none"/>'))
    fig.raw("</g>")


corners = list(product((0, 1), repeat=3))
faces = [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
fcc = corners + faces
octa = [(.5, .5, .5)] + [p for p in product((0, .5, 1), repeat=3) if p.count(.5) == 1]
tet = list(product((.25, .75), repeat=3))
half = [t for t in tet if sum(v > .5 for v in t) % 2 == 0]
near = lambda s, B, d: [(s, b) for b in B if abs(sum((x - y) ** 2 for x, y in zip(s, b)) - d * d) < 1e-6]

y0 = 150
cell(26, y0, fcc, octa, near((.5, .5, .5), fcc, .5))
cell(190, y0, corners, [(.5, .5, .5)], near((.5, .5, .5), corners, sqrt(3) / 2))
cell(354, y0, fcc, half, [b for t in half for b in near(t, fcc, sqrt(3) / 4)])
cell(518, y0, tet, fcc, [b for t in tet[:1] + tet[-1:] for b in near(t, fcc, sqrt(3) / 4)])
for x, a, b in ((26, "rock salt, 6:6", "Cl^− open, Na^+ filled"), (190, "caesium chloride, 8:8", "Cl^− open, Cs^+ filled"),
                (354, "zinc blende, 4:4", "S open, Zn filled"), (518, "fluorite, 8:4", "F^− open, Ca^{2+} filled")):
    fig.text(x + 60, 178, a, 13, weight="bold")
    fig.text(x + 60, 196, b, 13)

# graph
X = lambda q: 80 + 440 * q
Y = lambda e: 460 - (e - 0.8) * 390
fig.text(80, 232, "electrostatic energy released, in units of e^2/4πε_0r_−", 13, anchor="start")
fig.line(80, Y(0.8), X(1.03), Y(0.8))
fig.line(80, Y(0.8), 80, Y(1.36))
for q in (0, .2, .4, .6, .8, 1):
    fig.line(X(q), Y(.8), X(q), Y(.8) + 4, width=1.2)
    fig.text(X(q), Y(.8) + 18, f"{q:g}", 13)
for e in (.8, 1, 1.2):
    fig.line(76, Y(e), 80, Y(e), width=1.2)
    fig.text(72, Y(e) + 4.5, f"{e:.1f}", 13, anchor="end")
fig.text(300, 496, "radius ratio r_+/r_−", 13)
for M, d, col, dash, lab, ly in ((1.63806, sqrt(1.5), RED, "2 4", "zinc blende (4)", 0),
                                 (1.74756, sqrt(2), INK, None, "rock salt (6)", 0),
                                 (1.76268, sqrt(3), BLUE, "7 4", "caesium chloride (8)", 0)):
    pts = [(X(0), Y(M / d)), (X(d - 1), Y(M / d))]
    pts += [(X(q), Y(M / (1 + q))) for q in [d - 1 + (2 - d) * k / 30 for k in range(1, 31)]]
    fig.path(pts, col, 2.2, dash)
fig.text(X(.275), Y(1.31), "zinc blende (4)", 13, RED, "start")
fig.text(X(.04), Y(1.2357) + 19, "rock salt (6)", 13, INK, "start")
fig.text(X(.04), Y(1.0177) + 19, "caesium chloride (8)", 13, BLUE, "start")
for q, lab in ((0.225, "0.225"), (0.414, "0.414"), (0.732, "0.732")):
    fig.line(X(q), Y(.8), X(q), Y(1.34 if q < .3 else 1.24 if q < .5 else 1.02), width=1, dash="2 4")
    fig.text(X(q) + 4, Y(.8) - 7, lab, 13, anchor="start")
fig.text(X(.76), Y(1.075), "8 beats 6 by 0.9% only", 13, anchor="start")
fig.save(__file__)
