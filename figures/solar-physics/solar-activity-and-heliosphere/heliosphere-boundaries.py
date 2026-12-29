"""Left: the heliosphere as a source in a uniform stream (Rankine half-body, the simplest flow
model), with the termination shock and the two Voyager directions, nose at 120 au. Right: ion
density against distance for a 5 per cubic centimetre wind at 1 au, doubled at a shock at 84 au,
with the interstellar density measured just beyond the heliopause (0.04) and 20 au further out (0.12). Used by the page on the
heliosphere, termination shock and heliopause."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, OCHRE

d = Diagram(800, 390)
X, Y, U = 175, 195, 0.72                  # Sun, pixels per au; upwind is to the left
b = 120.0
def at(y, th, s):
    """Point at height y seen at angle th from the upwind direction."""
    return X - U * y / math.tan(th), Y - s * U * y
def stream(C, t0, t1, s, n=34):
    out = []
    for i in range(n + 1):
        th = t0 + (t1 - t0) * i / n
        y = math.sqrt(max(0.0, 2 * C + 2 * b * b * (1 - math.cos(th))))
        p = at(y, th, s)
        if 6 <= p[0] <= 400:
            out.append(p)
    return out
for s in (1, -1):
    d.line(stream(0, 0.004, 2.75, s), lw=2.6)
    for C in (450, 2600, 7000):           # interstellar plasma outside
        p = stream(C, 0.05, 2.75, s, 300)[::6]
        d.line([q for q in p if 30 < q[1] < 360], color=BLUE, lw=1.3, dash="6 4")
    for deg in (30, 65, 100, 135):        # solar wind: straight to the shock, then bent back
        t0 = math.radians(deg)
        C = 0.5 * (84 * math.sin(t0))**2 - b * b * (1 - math.cos(t0))
        d.line([(X, Y), at(84 * math.sin(t0), t0, s)] + stream(C, t0, 2.75, s, 24)[1:], color=RED, lw=1.2)
d.line([(X + U * 84 * math.cos(math.radians(a)), Y + U * 84 * math.sin(math.radians(a))) for a in range(0, 361, 10)],
       color=INK, lw=1.6, dash="2 3")
d.node(X, Y, r=4, fill=INK)
for s, name, y in ((1, "Voyager 1", 0), (-1, "Voyager 2", 0)):
    a = math.radians(32)
    e = (X - U * 150 * math.cos(a), Y - s * U * 150 * math.sin(a))
    d.line([(X, Y), e], color=OCHRE, lw=2.2, arrow=True)
    d.box(e[0] - 66, e[1] - 9 - s * 8, 64, 18, name, fill="#ffffff", stroke="#ffffff", size=12, bold=True)
d.text(8, 12, "interstellar plasma, dashed", 12, anchor="start", color=BLUE)
d.text(400, 12, "solar wind, thin solid", 12, anchor="end", color=RED)
d.text(8, 380, "thick: heliopause; dotted circle: termination shock", 12, anchor="start")

x0, y0, w, h = 480, 330, 290, 270
rmax = 150
gx = lambda r: x0 + w * r / rmax
gy = lambda n: y0 - h * (math.log10(n) + 4) / 5
d.axes(x0, y0, w, h, [(r / rmax, r) for r in (0, 50, 100, 150)],
       [((e + 4) / 5, s) for e, s in ((-4, "0.0001"), (-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"))])
d.text(x0 + w / 2, y0 + 36, "distance from the Sun (au)", 13)
d.text(x0 - 40, 34, "ions per cubic centimetre", 13, anchor="start")
rs = [1, 1.5, 2.2, 3.2, 4.5, 6.5, 9, 12, 16, 21, 28, 37, 48, 60, 72, 84]
nt = 5 / 84**2
d.line([(gx(r), gy(5 / r**2)) for r in rs] + [(gx(84), gy(2 * nt)), (gx(119), gy(2 * nt)), (gx(119), gy(0.04)), (gx(139), gy(0.12))],
       color=INK, lw=2.4)
d.text(gx(26), gy(0.09), "solar wind", 12, anchor="start")
d.text(gx(80), gy(0.0045), "termination shock", 12)
d.line([(gx(82), gy(0.0034)), (gx(84), gy(0.0018))], lw=1)
d.text(gx(106), gy(0.0008), "heliosheath", 12)
d.text(gx(116), gy(0.015), "heliopause", 12, anchor="end")
d.text(gx(128), gy(0.25), "interstellar", 12)
d.save(__file__)
