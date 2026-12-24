"""Common catalytic cycle of palladium cross-coupling, with square-planar palladium(II) intermediates.
Used by organic-chemistry/synthesis-and-polymers/cross-coupling-reactions."""
import sys
from pathlib import Path
from math import cos, sin, radians
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 470)
CX, CY, RX, RY = 330, 225, 195, 165


def at(a):
    return CX + RX * sin(radians(a)), CY - RY * cos(radians(a))


def square(x, y, left, top, right, bottom, note):
    """Square-planar complex drawn as a cross around Pd."""
    cols = {"Ar": RED, "Ar'": BLUE}
    for s, dx, dy, anchor, tx in ((left, -1, 0, "end", -33), (right, 1, 0, "start", 33), (top, 0, -1, "middle", 0), (bottom, 0, 1, "middle", 0)):
        fig.line(x + 13 * dx, y + 11 * dy, x + 30 * dx, y + 25 * dy)
        fig.text(x + tx, y + 5 + 35 * dy, s, 16, cols.get(s, INK), anchor)
    fig.text(x, y + 5, "Pd", 16, weight="bold")
    fig.text(x, y + 66, note, 13)


fig.text(330, 58, "L–Pd–L", 16, weight="bold")
fig.text(330, 78, "Pd(0), 14 e^−", 13)
square(530, 210, "Ar", "L", "X", "L", "Pd(II), 16 e^−")
square(330, 378, "Ar", "L", "Ar'", "L", "trans, Pd(II), 16 e^−")
square(130, 210, "L", "L", "Ar'", "Ar", "cis, Pd(II), 16 e^−")
for a, b in ((20, 66), (118, 156), (204, 242), (294, 340)):
    pts = [at(a + (b - a) * i / 12) for i in range(13)]
    fig.path(pts[:-1], INK, 1.8)
    fig.arrow(*pts[-2], *pts[-1], width=1.8)
fig.text(478, 78, "1  oxidative addition", 14, anchor="start")
fig.text(500, 100, "+ Ar–X", 15, RED, "start")
fig.text(478, 352, "2  transmetalation", 14, anchor="start")
fig.text(500, 374, "+ Ar'–M", 15, BLUE, "start")
fig.text(500, 396, "− M–X", 15, anchor="start")
fig.text(182, 352, "3  rearrangement", 14, anchor="end")
fig.text(182, 370, "trans to cis", 13, anchor="end")
fig.text(182, 78, "4  reductive elimination", 14, anchor="end")
fig.text(160, 100, "− Ar–Ar'", 15, GREEN, "end", weight="bold")
fig.save(__file__)
