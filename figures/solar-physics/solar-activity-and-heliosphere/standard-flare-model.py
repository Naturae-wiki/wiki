"""Standard two-dimensional flare model: field lines traced in an exact potential field with a flux rope at
height h and a vertical current sheet between heights p and q (complex form of Lin and Forbes),
B_y + i B_x = i sqrt((z^2+p^2)(z^2+q^2)) / ((z^2-1)(z^2+h^2)), z = x + i y.
Used by content/solar-physics/solar-activity-and-heliosphere/solar-flares.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import cmath
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

P, Q, HH = 1.0, 2.0, 3.0
S, CX, GY = 92, 250, 460


def field(x, y):
    z = complex(x, y)
    b = 1j * cmath.sqrt(z * z + P * P) * cmath.sqrt(z * z + Q * Q) / ((z * z - 1) * (z * z + HH * HH))
    return b.imag, b.real


def trace(x, y, sign, n=6000, ds=.004):
    pts = [(x, y)]
    for i in range(n):
        bx, by = field(x, y)
        m = (bx * bx + by * by) ** .5
        xm, ym = x + sign * ds / 2 * bx / m, y + sign * ds / 2 * by / m
        bx, by = field(xm, ym)
        m = (bx * bx + by * by) ** .5
        x, y = x + sign * ds * bx / m, y + sign * ds * by / m
        if y < 0 or x < .003 or y > 4.6 or x > 2.75:
            pts.append((max(x, 0), max(y, 0)))
            break
        if i % 26 == 0:
            pts.append((x, y))
    return pts


def px(p, side=1):
    return CX + side * S * p[0], GY - S * p[1]


d = Diagram(680, 505)
d.shapes.append(f'<rect x="10" y="{GY}" width="480" height="34" fill="{PALE["ochre"]}"/>')
d.text(24, GY + 17, "chromosphere", size=13, anchor="start")
seeds = [(.05, .55, RED, 2.6), (.05, .85, RED, 2.6), (.05, 1.6, BLUE, 1.8), (.05, HH + .45, BLUE, 1.8),
         (.05, HH + .78, BLUE, 1.8), (.05, HH + 1.1, BLUE, 1.8)]
for x, y, c, lw in seeds:
    line = trace(x, y, -1)[::-1] + trace(x, y, 1)[1:]
    for side in (1, -1):
        d.line([px(q, side) for q in line], color=c, lw=lw)
d.line([px((0, P)), px((0, Q))], color=INK, lw=6)
d.node(*px((0, HH)), r=20, fill=PALE["blue"], stroke=BLUE)
d.line([(CX, GY - S * 4.22), (CX, GY - S * 4.75)], lw=4, arrow=True)
for s in (1, -1):
    d.node(CX + s * S, GY, r=6, fill=RED, stroke=RED)
for s in (1, -1):                                            # inflow
    d.line([(CX + s * 82, GY - S * 1.5), (CX + s * 34, GY - S * 1.5)], color=GREY, lw=4, arrow=True)
n = [
    (GY - S * 4.45, "eruption", None),
    (GY - S * HH, "flux rope, may hold a filament", CX + 24),
    (GY - S * 1.72, "current sheet: reconnection", CX + 8),
    (GY - S * 1.36, "inflow", CX + 86),
    (GY - S * .8, "hot loops, soft X-rays", CX + 34),
    (GY - 8, "footpoints: hard X-rays, ribbons", CX + 96),
]
for y, s, x0 in n:
    if x0 is None:
        x0 = CX + 8
    d.line([(505, y), (x0, y)], color=GREY, lw=1, dash="2 3")
    d.text(510, y, s if len(s) < 24 else "", size=13, anchor="start")
    if len(s) >= 24:
        i = s.find(" ", 12) if ":" not in s else s.find(":") + 1
        d.text(510, y - 8, s[:i], size=13, anchor="start")
        d.text(510, y + 8, s[i:].strip(), size=13, anchor="start")
d.save(__file__)
