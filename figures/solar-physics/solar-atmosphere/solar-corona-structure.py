"""Left: schematic of the corona near solar minimum, with closed loops under two helmet streamers and open
field lines from the polar coronal holes (drawn from simple analytic curves, not from data). Right: density of
an isothermal hydrostatic corona, n/n0 = exp[-(R/H)(1 - R/r)] with H = kT/(0.6 mu g), for three temperatures.
Used by solar-physics/solar-atmosphere/solar-corona."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, PALE

d = Diagram(850, 430)
cx, cy, R, LC, TB = 215, 215, 62, 2.3, 42.0


def px(r, th, sx, sy):   # th: degrees from the pole; sx, sy = +-1 choose the quadrant
    a = math.radians(th)
    return cx + sx * r * R * math.sin(a), cy - sy * r * R * math.cos(a)


def edge(r):   # outline of the closed region, a cusp at r = LC
    x = min((r - 1) / (LC - 1), 1)
    return TB + (90 - TB) * (1 - (1 - x) ** 2)


rs = [1 + (LC - 1) * i / 16 for i in range(17)]
for sx in (1, -1):
    out = [px(r, edge(r), sx, 1) for r in rs] + [px(r, edge(r), sx, -1) for r in reversed(rs)]
    path = " L".join(f"{x:.1f} {y:.1f}" for x, y in out)
    d.lines.append(f'<path d="M{path} Z" fill="{PALE["ochre"]}" stroke="{OCHRE}" stroke-width="2"/>')
    for L, t0 in ((1.3, 70), (1.6, 58)):
        half = [(1 + (L - 1) * (1 - (1 - i / 10) ** 2), t0 + (90 - t0) * i / 10) for i in range(11)]
        d.line([px(r, t, sx, 1) for r, t in half] + [px(r, t, sx, -1) for r, t in reversed(half)], color=OCHRE)
    d.line([px(LC, 90, sx, 1), px(3.2, 90, sx, 1)], color=OCHRE, dash="6 4")
    for sy in (1, -1):
        for f in (0.25, 0.5, 0.75):
            d.line([px(1 + 2.0 * i / 14, f * (TB + 48 * (1 - math.exp(-2.0 * i / 14))), sx, sy) for i in range(15)],
                   color=BLUE)
for sy in (1, -1):
    d.line([px(1, 0, 1, sy), px(3.0, 0, 1, sy)], color=BLUE)
d.node(cx, cy, "Sun", r=R, fill="#ffffff", size=15)
d.text(cx, 14, "coronal hole: open field", color=BLUE)
d.text(cx, 418, "coronal hole: open field", color=BLUE)
d.text(424, 236, "helmet", anchor="end", color=INK)
d.text(424, 253, "streamer", anchor="end", color=INK)
d.line([(368, 241), (341, 224)], arrow=True)
d.text(4, 236, "closed", anchor="start")
d.text(4, 253, "loops", anchor="start")
d.line([(50, 238), (112, 226)], arrow=True)

g = d.axes(490, 365, 280, 310, [(k / 3, f"{k * 100}") for k in range(4)],
           [(0, "0.001"), (1 / 3, "0.01"), (2 / 3, "0.1"), (1, "1")], "height (thousand km)", "density / density at base", 13)
RS = 695.7


def ratio(z, T):
    H = 1.380649e-23 * T / (0.6 * 1.66054e-27 * 274.2) / 1e6
    return math.exp(-(RS / H) * (1 - RS / (RS + z)))


for T, col, lab, dash in ((1e6, BLUE, "1 MK", None), (1.42e6, INK, "1.42 MK", "7 4"), (2e6, RED, "2 MK", None)):
    pts = [(z, ratio(z, T)) for z in range(0, 301, 15)]
    d.line([g(z / 300, 1 + math.log10(n) / 3) for z, n in pts], color=col, lw=2.2, dash=dash)
    x, y = g(1, 1 + math.log10(ratio(300, T)) / 3)
    d.text(x + 7, y, lab, color=col, anchor="start")
x, y = g(217.6 / 300, 2 / 3)
d.node(x, y, r=5, fill=INK)
d.text(x, y - 92, "measured", size=14)
d.line([(x, y - 80), (x, y - 8)], arrow=True)
d.save(__file__)
