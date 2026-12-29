"""Cross-section of a Seyfert nucleus: torus with a half-opening angle of 52 degrees, direct view, blocked
view and the light that reaches a type 2 observer after scattering above the torus. Not to scale.
Used by extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/seyfert-galaxies.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 400)
X, Y, OPEN = 270, 235, 52
pt = lambda r, a: (X + r * math.sin(math.radians(a)), Y - r * math.cos(math.radians(a)))  # a from the axis


def area(pts, fill, stroke="none"):
    d.shapes.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
                    + f' Z" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')


area([(X, Y)] + [pt(200, a) for a in range(-OPEN, OPEN + 1, 4)], PALE["blue"])      # open cone, upper
for s in (1, -1):                                                                  # the torus, cut open
    area([pt(r, s * a) for r, a in [(62, OPEN + 2)] + [(175, a) for a in range(OPEN + 2, 180 - OPEN, 5)]
          + [(62, a) for a in range(180 - OPEN - 2, OPEN + 1, -8)]], PALE["ochre"], OCHRE)
area([(X - 34, Y - 2), (X + 34, Y - 2), (X + 34, Y + 2), (X - 34, Y + 2)], RED)     # disc
for x, y in ((-44, -10), (-38, 13), (40, -12), (46, 9), (-24, -22), (24, -23), (22, 22), (-20, 23)):
    d.node(X + x, Y + y, r=4, fill=RED, stroke=RED)
d.node(X, Y, r=7, fill=INK)
for r, a in ((150, -30), (178, -12), (168, 22), (188, 38), (140, 10), (185, -42)):
    x, y = pt(r, a)
    d.node(x, y, r=6, fill=PALE["green"], stroke=GREEN)
m = pt(120, 0)
ray = lambda pts, col, dash=None: (d.line(pts, color=col, lw=2.2, arrow=True, dash=dash), d.shapes.append(d.lines.pop()))
ray([pt(12, 40), pt(262, 40)], BLUE)
ray([(X + 12, Y), (X + 95, Y)], RED)
ray([(X, Y - 12), m, (560, m[1])], GREEN, "7 4")
d.node(m[0], m[1], r=5, fill="#ffffff", stroke=GREEN)
d.text(448, 26, "type 1: direct view", size=14, anchor="start", bold=True)
d.text(570, m[1] - 9, "type 2: broad lines", size=14, anchor="start", bold=True)
d.text(570, m[1] + 9, "by reflection", size=14, anchor="start", bold=True)
d.text(X + 100, Y, "blocked", size=13, anchor="start")
d.text(X - 130, Y, "dusty torus", size=13)
d.text(X - 14, m[1], "thin gas", size=12, anchor="end")
d.line([(X - 28, Y + 30), (X - 60, 368)], color=GREY, lw=1)
d.text(X - 60, 380, "disc and broad-line clouds", size=13)
x, y = pt(185, -42)
d.line([(x - 8, y - 3), (110, 80)], color=GREY, lw=1)
d.text(20, 70, "narrow-line", size=13, anchor="start")
d.text(20, 87, "clouds", size=13, anchor="start")
d.save(__file__)
