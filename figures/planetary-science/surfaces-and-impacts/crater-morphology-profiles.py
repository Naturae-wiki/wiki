"""Schematic cross-sections of the three main crater forms, not to a common scale: a simple bowl
with its breccia lens, a complex crater with terraced rim, flat floor and central peak, and a
peak-ring basin. Vertical exaggeration is large. Used by
planetary-science/surfaces-and-impacts/crater-morphology."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, PALE

d = Diagram(720, 470)
x0, x1 = 60, 660


def ground(y, pts, label, sub):
    """Profile from x0 to x1 at ground level y, with the crater shape given as (x, dy) offsets."""
    line = [(x0, y)] + [(px, y + dy) for px, dy in pts] + [(x1, y)]
    d.line(line, color=INK, lw=2.2)
    d.text(x0, y - 52, label, size=15, anchor="start", bold=True)
    d.text(x0, y - 32, sub, size=13, anchor="start", color=BLUE)


# simple crater: bowl, raised rim, breccia lens
yA = 95
bowl = [(230, 0), (262, -14)]
bowl += [(360 - 96 * math.cos(math.pi * k / 20), -14 + 72 * math.sin(math.pi * k / 20)) for k in range(1, 20)]
bowl += [(458, -14), (490, 0)]
ground(yA, bowl, "Simple crater", "smooth bowl with a raised rim")
d.line([(285, yA + 30), (360, yA + 50), (435, yA + 30)], color=OCHRE, lw=1.5, dash="5 3")
d.text(470, yA + 52, "breccia lens (dashed)", size=12, color=OCHRE, anchor="start")
d.text(472, yA - 20, "raised rim", size=12, anchor="start")

# complex crater: terraces, flat floor, central peak
yB = 255
cx = [(170, 0), (195, -12), (215, 8), (235, 4), (250, 22), (270, 18), (285, 40), (330, 40), (350, 20),
      (360, 12), (370, 20), (390, 40), (435, 40), (450, 18), (470, 22), (485, 4), (505, 8), (525, -12), (550, 0)]
ground(yB, cx, "Complex crater", "terraced walls, flat floor, central peak")
d.text(360, yB - 6, "central peak", size=12, color=RED)
d.text(230, yB + 62, "slumped terraces", size=12)
d.text(410, yB + 62, "flat floor", size=12)

# peak-ring basin
yC = 395
pr = [(110, 0), (135, -12), (160, 10), (190, 30), (230, 34), (250, 20), (262, 14), (274, 20), (300, 36),
      (420, 36), (446, 20), (458, 14), (470, 20), (490, 34), (530, 30), (560, 10), (585, -12), (610, 0)]
ground(yC, pr, "Peak-ring basin", "inner ring of peaks instead of a single peak")
d.text(262, yC - 6, "peak ring", size=12, color=RED)
d.text(458, yC - 6, "peak ring", size=12, color=RED)
d.text(360, yC + 22, "floor", size=12)
d.text(700, 440, "not to scale; vertical exaggeration", size=12, anchor="end", color="#8a837c")
d.save(__file__)
