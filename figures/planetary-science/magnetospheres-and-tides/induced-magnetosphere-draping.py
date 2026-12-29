"""Schematic of an induced magnetosphere: interplanetary field lines frozen into the solar wind
pile up in front of an unmagnetised planet's ionosphere and drape around it into a two-lobed
magnetotail. The bow shock and the ionopause are marked. Not to scale.
Used by content/planetary-science/magnetospheres-and-tides/induced-magnetospheres.md
"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE, OCHRE

W, H = 780, 400
d = Diagram(W, H)
xp, yc, R = 330, 200, 48            # planet centre and radius in pixels
# planet with ionosphere
d.lines.append(f'<circle cx="{xp}" cy="{yc}" r="{R + 14}" fill="{PALE["ochre"]}" stroke="{OCHRE}" stroke-width="1.5" stroke-dasharray="5 3"/>')
d.lines.append(f'<circle cx="{xp}" cy="{yc}" r="{R}" fill="{PALE["grey"]}" stroke="{INK}" stroke-width="1.5"/>')
# bow shock: a parabola opening downstream
pts = [(xp - 115 + (y - yc) ** 2 / 330, y) for y in range(40, 361, 10)]
d.line(pts, color=INK, lw=2, dash="9 5")
# undisturbed field lines upstream of the bow shock
for x0 in (60, 140):
    d.line([(x0, y) for y in range(50, 341, 10)], color=BLUE, lw=1.8)
# piled-up lines: held back in front of the ionosphere, arms carried on downstream
for r, A in [(70, 16), (85, 14), (100, 12)]:
    line = []
    for y in range(50, 341, 2):
        dy = abs(y - yc)
        if dy < r:
            x = xp - math.sqrt(r * r - dy * dy)
        else:
            x = xp + A * math.sqrt(dy - r)
        line.append((x, y))
    d.line(line, color=BLUE, lw=1.8)
# tail lines: middle held behind the planet, arms stretched downstream
for xa, D in [(420, 300), (480, 270), (540, 220)]:
    line = [(xa + D * (1 - math.exp(-((y - yc) / 70) ** 2)), y) for y in range(50, 341, 5)]
    d.line(line, color=BLUE, lw=1.8)
# arrows on field lines show the field direction (northward far from the planet)
for x0 in (60,):
    d.line([(x0, 70), (x0, 52)], color=BLUE, arrow=True)
d.line([(20, 380), (100, 380)], arrow=True)
d.text(110, 380, "solar wind", size=13, anchor="start")
d.text(60, 22, "IMF line", size=13, color=BLUE)
d.text(xp, yc, "planet", size=13)
d.text(432, 150, "ionosphere", size=13, color=INK, anchor="start")
d.line([(428, 154), (382, 172)], color=GREY, lw=1)
d.text(268, 30, "bow shock", size=13, anchor="start")
d.text(205, 330, "pile-up region", size=13, anchor="end")
d.line([(200, 318), (236, 255)], color=GREY, lw=1)
d.text(600, 362, "draped tail: field points opposite ways", size=13)
d.text(600, 380, "above and below the central current sheet", size=13)
d.save(__file__)
