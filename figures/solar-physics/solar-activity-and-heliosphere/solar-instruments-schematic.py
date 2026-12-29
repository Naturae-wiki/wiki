"""Unfolded light paths of a spectroheliograph, a Lyot (internally occulted) coronagraph and an
externally occulted coronagraph. In the third panel the shadow edges and the innermost coronal ray
are computed from the occulter geometry, with the solar radius exaggerated about nine times.
Used by content/solar-physics/solar-activity-and-heliosphere/solar-observing-techniques.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(760, 610)


def lens(x, y, h, w=7):
    d.shapes.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{PALE["blue"]}" stroke="{BLUE}" stroke-width="1.5"/>')


def slit(x, y, h=48, gap=5):
    d.line([(x, y - h), (x, y - gap)], lw=4)
    d.line([(x, y + gap), (x, y + h)], lw=4)


# (a) spectroheliograph
d.text(14, 18, "(a) Spectroheliograph: one wavelength, one strip at a time", bold=True, anchor="start")
y = 100
d.node(75, y, r=46, fill=PALE["ochre"], stroke=OCHRE)
d.box(71, y - 46, 8, 92, fill="#ffffff", stroke=INK, lw=1.2)
d.text(75, 165, "image of the Sun", size=13)
d.line([(83, y), (168, y)], color=OCHRE, lw=2, arrow=True)
slit(180, y)
d.text(180, 165, "entrance slit", size=13)
d.line([(180, y), (300, y)], color=OCHRE, lw=2, arrow=True)
d.box(304, y - 40, 14, 80, fill=PALE["grey"])
for k in range(8):
    d.line([(304, y - 34 + 10 * k), (312, y - 39 + 10 * k)], lw=1)
d.text(311, 165, "grating or prism", size=13)
for yy, c, dash in ((y - 38, BLUE, "6 4"), (y, RED, None), (y + 38, GREEN, "2 3")):
    d.line([(318, y), (470, yy)], color=c, lw=1.8, dash=dash, arrow=True)
slit(480, y)
d.text(480, 165, "exit slit", size=13)
d.line([(484, y), (600, y)], color=RED, lw=1.8, arrow=True)
d.node(655, y, r=46, fill="#ffffff", stroke=GREY)
for k in range(5):
    d.box(620 + 7 * k, y - [29, 36, 41, 44, 45.5][k], 7, 2 * [29, 36, 41, 44, 45.5][k], fill=PALE["red"], stroke=RED, lw=0.8)
d.text(655, 165, "picture built strip by strip", size=13)

# (b) Lyot coronagraph
d.line([(14, 186), (746, 186)], color=GREY, lw=0.8)
d.text(14, 205, "(b) Lyot coronagraph: the occulter sits on the Sun's image", bold=True, anchor="start")
y = 290
for s in (-1, 1):
    d.line([(20, y + s * 34), (110, y + s * 34), (290, y)], color=OCHRE, lw=1.5)
    # corona from above the axis is imaged below it; the field lens then images the objective on the stop
    hit = 28 + (28 + s * 34) * 40 / 180
    d.line([(20, y - s * 34 - 14), (110, y - s * 34), (290, y + 28), (330, y + hit), (500, y + s * 30),
            (640, y - 28)], color=BLUE, lw=1.5, dash="6 4")
lens(110, y, 42)
d.box(287, y - 14, 7, 28, fill=INK)
lens(330, y, 48)
slit(500, y, 48, 33)
lens(512, y, 36, 6)
d.box(638, y - 36, 6, 72, fill=PALE["grey"])
d.text(110, 350, "clean objective", size=13)
d.text(270, 350, "occulting disc", size=13)
d.text(362, 350, "field lens", size=13)
d.text(508, 350, "Lyot stop, camera lens", size=13)
d.text(655, 350, "detector", size=13)
d.text(36, 233, "corona", size=13, color=BLUE, anchor="start")
d.text(36, y, "sunlight", size=13, color=OCHRE, anchor="start")

# (c) external occulter
d.line([(14, 372), (746, 372)], color=GREY, lw=0.8)
d.text(14, 391, "(c) External occulter: the objective stands in the shadow", bold=True, anchor="start")
y, x0, x1, ro, ra, a = 490, 200, 600, 40, 13, 0.0425
L = x1 - x0
um, pen = ro - a * L, ro + a * L
d.shapes.append(f'<path d="M{x0} {y-ro} L{x1} {y-um} L{x1} {y+um} L{x0} {y+ro} Z" fill="{PALE["grey"]}"/>')
for s in (-1, 1):
    d.line([(x0 - 160, y + s * (ro + a * 160)), (x0, y + s * ro), (x1, y + s * um)], color=OCHRE, lw=1.5)
    d.line([(x0 - 160, y + s * (ro - a * 160)), (x0, y + s * ro), (x1, y + s * pen)], color=OCHRE, lw=1.5, dash="2 3")
e = (ro - ra) / L
d.shapes.append(f'<path d="M{x0-160} {y-ro-e*160:.1f} L{x1} {y-ra}" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>')
d.box(x0 - 4, y - ro, 8, 2 * ro, fill=INK)
slit(x1, y, 58, ra)
lens(x1 + 10, y, ra + 4, 5)
d.box(690, y - 24, 6, 48, fill=PALE["grey"])
d.text(x0, 562, "occulter", size=13)
d.text(400, y, "full shadow (umbra)", size=13)
d.text(x1, 562, "aperture and lens", size=13)
d.text(694, 540, "detector", size=13)
d.text(36, 418, "innermost ray of corona", size=13, color=BLUE, anchor="start")
d.text(36, y, "sunlight", size=13, color=OCHRE, anchor="start")
d.text(380, 592, "Solid and dotted lines: rays from the two edges of the Sun. Dashed: light of the corona. Not to scale.", size=13, color=INK)
d.save(__file__)
