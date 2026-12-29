"""Left: schematic cross-section of a nematode. Right: volume enclosed by a cylinder wound with inextensible
crossed helical fibres, V = L^3 sin^2(a) cos(a) / (4 pi) for a fibre turn of length L, relative to its maximum
at tan(a) = sqrt(2), a = 54.7 degrees.

Used by content/zoology/animal-diversity/nematodes.md
"""
import sys
from math import atan, cos, degrees, pi, radians, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 370, font=13)
fig.text(150, 22, "Cross-section of the body", 14, weight="bold")
cx, cy = 150, 178
fig.circle(cx, cy, 98, fill="#E8D5B0", stroke=OCHRE, width=7)   # cuticle
fig.circle(cx, cy, 84, fill="#DCE8F0", stroke=INK, width=1)      # epidermis inner edge, body cavity
for mid in (0, 90, 180, 270):                                     # epidermal cords
    a = [radians(mid - 9 + 18 * k / 4) for k in range(5)]
    pts = [(cx + 85 * cos(t), cy - 85 * sin(t)) for t in a] + [(cx + 68 * cos(t), cy - 68 * sin(t)) for t in reversed(a)]
    fig.path(pts, INK, 1, fill="#E8D5B0", close=True)
for mid in (45, 135, 225, 315):
    a = [radians(mid - 33 + 66 * k / 12) for k in range(13)]
    pts = [(cx + 83 * cos(t), cy - 83 * sin(t)) for t in a] + [(cx + 60 * cos(t), cy - 60 * sin(t)) for t in reversed(a)]
    fig.path(pts, INK, 1.2, fill="#E0B5AC", close=True)
for sgn in (-1, 1):                                               # nerve cords and muscle arms
    fig.circle(cx, cy + sgn * 77, 7, fill=GREEN)
    for s2 in (-1, 1):
        fig.line(cx + s2 * 26, cy + sgn * 60, cx + s2 * 8, cy + sgn * 73, RED, 2.4)
fig.circle(cx, cy, 30, fill="#fbf8f2", width=1.5)
fig.text(cx, cy + 5, "gut")
fig.text(cx + 57, cy - 40, "M", weight="bold")
fig.text(cx + 57, cy + 50, "M", weight="bold")
fig.text(cx - 57, cy - 40, "M", weight="bold")
fig.text(cx - 57, cy + 50, "M", weight="bold")
fig.text(cx + 47, cy + 5, "C", weight="bold")
fig.line(cx, cy - 77, cx + 30, 62, width=1)
fig.text(cx + 34, 58, "dorsal nerve cord", anchor="start")
fig.line(cx, cy + 77, cx + 30, 294, width=1)
fig.text(cx + 34, 302, "ventral nerve cord", anchor="start")
fig.line(56, 205, 36, 292, width=1)
fig.text(10, 306, "cuticle", color=OCHRE, anchor="start", weight="bold")
fig.line(cx - 77, cy, 34, 122, width=1)
fig.text(10, 114, "epidermis", anchor="start")
fig.text(10, 334, "M  longitudinal muscle", anchor="start")
fig.text(10, 356, "C  body cavity, fluid under pressure", anchor="start")

x0, x1, y0, y1 = 385, 640, 300, 62
X = lambda d: x0 + (x1 - x0) * d / 90
Y = lambda v: y0 - (y0 - y1) * v / 1.1
V = lambda d: sin(radians(d)) ** 2 * cos(radians(d)) / (2 / (3 * sqrt(3)))
fig.text(512, 22, "Volume held by a helical wrapping", 14, weight="bold")
fig.line(x0, y0, x1, y0)
fig.line(x0, y0, x0, y1)
for d in (0, 30, 60, 90):
    fig.line(X(d), y0, X(d), y0 + 5)
    fig.text(X(d), y0 + 19, str(d))
for v in (0, 0.5, 1):
    fig.line(x0 - 5, Y(v), x0, Y(v))
    fig.text(x0 - 9, Y(v) + 5, f"{v:g}", anchor="end")
fig.text(512, 340, "fibre angle to the long axis (degrees)")
fig.text(x0 - 25, 50, "volume / maximum", anchor="start")
fig.path([(X(90 * k / 70), Y(V(90 * k / 70))) for k in range(71)], BLUE, 2.4)
am = degrees(atan(sqrt(2)))
fig.line(X(am), y0, X(am), Y(1), dash="4 4", width=1)
fig.circle(X(am), Y(1), 4.5, fill=INK)
fig.text(X(am) + 6, Y(1) - 11, "54.7°")
fig.circle(X(75), Y(V(75)), 4.5, fill=RED, stroke=RED)
fig.text(X(75) + 7, Y(V(75)) - 4, "75°", anchor="start", color=RED)
fig.arrow(X(29), Y(0.75), X(5), Y(0.75))
fig.text(X(17), Y(0.75) + 18, "longer")
fig.arrow(X(58), Y(0.2), X(82), Y(0.2))
fig.text(X(68), Y(0.2) + 18, "shorter")
fig.save(__file__)
