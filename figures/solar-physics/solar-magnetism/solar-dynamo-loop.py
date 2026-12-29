"""The dynamo loop of the Sun in four panels.

1 the poloidal field at sunspot minimum; 2 one internal field line wound for eight months by the
surface rotation law 451 - 59 sin^2 - 77 sin^4 nHz (computed, orthographic view from the equatorial
plane, hidden parts dashed); 3 tilted pairs and the drift of their polarities; 4 cross-section with a
schematic one-cell meridional flow.
Used by content/solar-physics/solar-magnetism/solar-dynamo.md.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(720, 655)
R = 105
C = {1: (190, 175), 2: (530, 175), 3: (190, 510), 4: (460, 600)}
for n, title in ((1, "1  Minimum: poloidal field"), (2, "2  Rotation winds it up"),
                 (3, "3  Tilted pairs emerge")):
    x, y = C[n]
    d.node(x, y, r=R, fill="none")
    d.text(x, y - R - 46, title, size=15, bold=True)
d.text(530, 359, "4  Flows carry the field", size=15, bold=True)

# 1: dipole lines outside r = L sin^2(theta), straight dashed continuation inside
x0, y0 = C[1]
for L in (1.25, 1.55):
    for side in (1, -1):
        a = math.asin(L ** -0.5)
        pts = [(x0 + side * R * L * math.sin(q) ** 3, y0 - R * L * math.sin(q) ** 2 * math.cos(q))
               for q in [a + (math.pi - 2 * a) * i / 24 for i in range(25)]]
        d.line(pts[:14], color=BLUE, arrow=True)
        d.line(pts[13:], color=BLUE)
        d.line([pts[-1], pts[0]], color=BLUE, dash="4 4", arrow=False)
d.line([(x0, y0 + 45), (x0, y0 - 45)], color=BLUE, lw=2, arrow=True)
d.text(x0 + 8, y0 - 62, "inside", size=13, color=BLUE)
d.text(x0, y0 - R - 14, "+", size=18, bold=True)
d.text(x0, y0 + R + 14, "−", size=18, bold=True)

# 2: a wound line, from the south pole to the north pole
x0, y0 = C[2]
T = 8 * 30.4 * 86400
front, back, run, vis = [], [], [], None
for i in range(-172, 173):
    la = math.radians(i / 2)
    s2 = math.sin(la) ** 2
    ph = 2 * math.pi * T * 1e-9 * (-59 * s2 - 77 * s2 * s2) + 0.5
    p = (x0 + R * math.cos(la) * math.sin(ph), y0 - R * math.sin(la))
    v = math.cos(ph) >= 0
    if vis is not None and v != vis:
        run.append(p)
        (front if vis else back).append(run)
        run = []
    vis = v
    run.append(p)
(front if vis else back).append(run)
for r in back:
    if len(r) > 1:
        d.line(r, color=GREY, lw=1, dash="3 3")
for r in front:
    if len(r) > 1:
        d.line(r, color=BLUE, lw=2)
d.line([(x0 - 105, y0 + R + 30), (x0 + 105, y0 + R + 30)], arrow=True)
d.text(x0, y0 + R + 47, "sense of rotation", size=13)
d.line([(x0 + 42, y0 - 45), (x0 - 2, y0 - 45)], color=RED, lw=2.5, arrow=True)
d.line([(x0 - 2, y0 + 45), (x0 + 42, y0 + 45)], color=RED, lw=2.5, arrow=True)

# 3: tilted pairs
x0, y0 = C[3]
d.line([(x0 - R, y0), (x0 + R, y0)], color=GREY, dash="4 4")
for h in (1, -1):
    lead, foll = (x0 + 30, y0 - h * 30), (x0 - 28, y0 - h * 46)
    d.line([foll, lead], color=GREY, lw=1.2)
    d.node(*lead, "+" if h > 0 else "−", r=11, fill=PALE["red"] if h > 0 else PALE["blue"], size=16)
    d.node(*foll, "−" if h > 0 else "+", r=11, fill=PALE["blue"] if h > 0 else PALE["red"], size=16)
    d.line([(foll[0] + 6, foll[1] - h * 14), (x0 - 4, y0 - h * (R - 8))], color=RED, lw=2, arrow=True)
    d.line([(lead[0], lead[1] + h * 13), (lead[0], y0 + h * 3)], color=RED, lw=2, arrow=True)
d.text(x0 + 66, y0 - 30, "leads", size=13)
d.text(x0 + 66, y0 + 30, "leads", size=13)
d.text(x0, y0 - R - 14, "+ is replaced by −", size=13)
d.text(x0, y0 + R + 16, "− is replaced by +", size=13)

# 4: cross-section, one quarter of the Sun
x0, y0 = C[4]
Q = 200


def arc(r, a, b, n=20):
    return [(x0 + r * Q * math.cos(math.radians(a + (b - a) * i / n)),
             y0 - r * Q * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]


d.line(arc(1, 0, 90), lw=2)
d.line(arc(0.71, 0, 90), dash="5 4")
d.line([(x0, y0 - Q - 8), (x0, y0), (x0 + Q + 8, y0)], color=GREY)
def end(a, s):
    """Half ellipse joining the two branches at latitude a, bulging towards s."""
    out = []
    for i in range(9):
        u = math.pi * i / 8
        out += arc(0.86 + 0.09 * math.cos(u) * s, a + s * 7 * math.sin(u), 0, 1)[:1]
    return out


d.line(arc(0.95, 16, 60), color=RED, lw=2.5, arrow=True)
d.line(arc(0.95, 60, 75) + end(75, 1), color=RED, lw=2.5)
d.line(arc(0.77, 75, 30), color=RED, lw=2.5, arrow=True)
d.line(arc(0.77, 30, 16) + end(16, -1), color=RED, lw=2.5)
d.text(x0 + 50, y0 - 40, "radiative", size=13)
d.text(x0 + 50, y0 - 23, "interior", size=13)
d.text(x0 + 158, y0 - 172, "surface flow,", size=13, anchor="start")
d.text(x0 + 158, y0 - 155, "10 to 20 m/s", size=13, anchor="start")
d.text(x0 + 46, y0 - 100, "return,", size=13)
d.text(x0 + 46, y0 - 83, "2 to 3 m/s", size=13)
d.text(x0 - 6, y0 - Q - 18, "pole", size=13)
d.text(x0 + Q - 4, y0 + 15, "equator", size=13)
d.save(__file__)
