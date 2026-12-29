"""Three gastrulae in section (sea urchin, frog, bird or mammal; not to scale) with the main movement of each;
geometry of epiboly over a sphere at constant sheet volume, starting from half cover: thickness 1/(1 - cos a),
edge length sin a, against the covered fraction (1 - cos a)/2; and convergent extension of 16 cells.
Used by developmental-biology/early-development/gastrulation.
"""
import sys
from math import acos, cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 500, font=13)


def arc(cx, cy, rx, ry, a, b, n=60):
    """Points of an ellipse from angle a to b in degrees, anticlockwise from the right, y up."""
    return [(cx + rx * cos(pi * t / 180), cy - ry * sin(pi * t / 180)) for t in (a + (b - a) * k / n for k in range(n + 1))]


ECT = dict(color=BLUE, width=5)
END = dict(color=OCHRE, width=5, dash="7 3")


def meso(points):
    d = "".join(f"M{x:.0f},{y:.0f}h0" for x, y in points)
    fig.raw(f'<path d="{d}" stroke="{RED}" stroke-width="7.6" stroke-linecap="round"/>')


for x, t, s in ((105, "Sea urchin", "invagination"), (325, "Frog", "involution and epiboly"),
                (545, "Bird, mammal", "ingression at the streak")):
    fig.text(x, 20, t, weight="bold", size=14)
    fig.text(x, 190, s)
# sea urchin: opening at the bottom
CX, CY, R = 105, 98, 62
g = 11
fig.path(arc(CX, CY, R, R, -78, 258), **ECT)
yb = CY + R * sin(78 * pi / 180)
fig.path([(CX - g - 2, yb), (CX - g, yb - 45)] + arc(CX, yb - 45, g, 14, 180, 0, 12) + [(CX + g + 2, yb)], **END)
meso([(66, 130), (75, 140), (144, 130), (135, 140), (84, 82), (124, 80), (104, 72)])
fig.arrow(CX, 176, CX, 134)
# frog: opening at lower right, gut cavity under the back
CX = 325
fig.path(arc(CX, CY, R, R, -28, 296), **ECT)
fig.path(arc(CX, CY, 44, 44, -22, 100, 24) + arc(CX, CY, 30, 32, 100, -30, 24), color=OCHRE, width=3, dash="7 3")
meso(arc(CX, CY, 53, 53, -14, 98, 11))
fig.text(316, 122, "yolky", color=OCHRE)
fig.text(316, 138, "endoderm", color=OCHRE)
fig.curved(396, 104, 404, 138, 374, 130, color=INK)
fig.arrow(257, 74, 257, 118)
# bird
CX = 545
fig.path([(450, 70), (525, 70), (538, 80)], **ECT)
fig.path([(640, 70), (565, 70), (552, 80)], **ECT)
fig.path([(450, 134), (640, 134)], **END)
meso([(545, 88), (539, 99), (551, 100), (527, 104), (563, 105), (512, 107), (578, 107), (496, 105), (594, 105)])
fig.arrow(490, 54, 526, 54)
fig.arrow(600, 54, 564, 54)
fig.arrow(502, 120, 470, 120)
fig.arrow(588, 120, 620, 120)
fig.text(545, 44, "streak")
# key
fig.line(120, 216, 148, 216, BLUE, 5)
fig.text(156, 221, "ectoderm", anchor="start")
meso([(270, 216), (281, 216), (292, 216)])
fig.text(302, 221, "mesoderm", anchor="start")
fig.path([(410, 216), (440, 216)], **END)
fig.text(448, 221, "endoderm", anchor="start")
# epiboly graph
fig.text(200, 254, "Epiboly: a sheet spreads over a ball", weight="bold")
X0, X1, Y0, Y1 = 70, 340, 440, 276
def px(f): return X0 + (f - 0.5) / 0.5 * (X1 - X0)
def py(v): return Y0 - v * (Y0 - Y1)
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for f in (0.5, 0.75, 1):
    fig.line(px(f), Y0, px(f), Y0 + 5)
    fig.text(px(f), Y0 + 20, f"{100 * f:g}")
for v in (0, 0.5, 1):
    fig.line(X0 - 5, py(v), X0, py(v))
    fig.text(X0 - 9, py(v) + 5, f"{v:g}", anchor="end")
fig.text(205, 482, "surface covered, per cent")
fig.raw('<text transform="translate(24 358) rotate(-90)" font-size="13" text-anchor="middle" fill="#2b2724">relative to start</text>')
al = [pi / 2 + pi / 2 * k / 50 for k in range(51)]
fig.path([(px((1 - cos(a)) / 2), py(sin(a))) for a in al], color=RED, width=2.4, dash="7 4")
fig.path([(px((1 - cos(a)) / 2), py(1 / (1 - cos(a)))) for a in al], color=BLUE, width=2.4)
fig.text(236, 294, "edge length", color=RED, anchor="start")
fig.text(90, 372, "thickness", color=BLUE, anchor="start")
# convergent extension
fig.text(525, 254, "Convergent extension", weight="bold")
S = 17
squares, dots = {True: "", False: ""}, ""
def cell(x, y, left):
    global dots
    squares[left] += f"M{x},{y}h{S}v{S}h-{S}z"
    if not left:
        dots += f"M{x + S / 2},{y + S / 2}h0"
for r in range(2):
    for c in range(8):
        cell(400 + c * S, 335 + r * S, c < 4)
fig.arrow(546, 352, 580, 352)
for r in range(8):
    for c in range(2):
        cell(594 + c * S, 284 + r * S, (r + c) % 2 == 0)
for left, f in ((True, "#c9d8e2"), (False, "#ffffff")):
    fig.raw(f'<path d="{squares[left]}" fill="{f}" stroke="{INK}" stroke-width="1.2"/>')
fig.raw(f'<path d="{dots}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
fig.text(468, 392, "8 wide, 2 long")
fig.text(611, 442, "2 wide, 8 long")
fig.text(525, 482, "the same 16 cells, interleaved")
fig.save(__file__)
