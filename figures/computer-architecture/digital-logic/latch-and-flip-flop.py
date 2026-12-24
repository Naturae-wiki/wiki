"""SR latch from two NOR gates, and a D flip-flop from two D latches. Used by flip-flops-and-registers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

d = Diagram(780, 270)


def nor(x, y, w=62, h=52):
    t, b = y - h / 2, y + h / 2
    d.shapes.append(f'<path d="M{x} {t} H{x + w * .35} Q{x + w * .8} {t} {x + w} {y} Q{x + w * .8} {b} '
                    f'{x + w * .35} {b} H{x} Q{x + w * .3} {y} {x} {t} Z" fill="#ffffff" stroke="{INK}" '
                    f'stroke-width="1.6"/>')
    d.node(x + w + 5, y, r=5)
    d.text(x + 33, y, "NOR", size=12)
    return x + w + 10


d.text(155, 18, "SR latch", bold=True)
T, B, GX = 80, 190, 110
xo = nor(GX, T)
nor(GX, B)
d.line([(40, T - 13), (GX + 8, T - 13)])
d.line([(40, B + 13), (GX + 8, B + 13)])
d.text(28, T - 13, "R", bold=True)
d.text(28, B + 13, "S", bold=True)
d.line([(xo, T), (270, T)])
d.line([(xo, B), (270, B)])
d.text(284, T, "Q", bold=True)
d.text(286, B, "Q′", bold=True)
XT = 215
d.line([(XT, T), (XT, T + 36), (80, B - 40), (80, B - 13), (GX + 8, B - 13)], color=RED, lw=2)
d.line([(XT, B), (XT, B - 36), (80, T + 40), (80, T + 13), (GX + 8, T + 13)], color=BLUE, lw=2, dash="7 3")
d.node(XT, T, r=3.5, fill=RED, stroke=RED)
d.node(XT, B, r=3.5, fill=BLUE, stroke=BLUE)

d.text(565, 18, "D flip-flop, rising edge", bold=True)
for x, name in ((440, "master\nD latch"), (610, "slave\nD latch")):
    d.box(x, 50, 90, 90, fill=PALE["blue"], r=4)
    a, b = name.split("\n")
    d.text(x + 45, 78, a, bold=True)
    d.text(x + 45, 97, b, size=13)
    d.text(x + 45, 127, "E", size=13)
d.line([(385, 85), (440, 85)], arrow=True)
d.text(372, 85, "D", bold=True)
d.line([(530, 85), (610, 85)], arrow=True)
d.line([(700, 85), (745, 85)], arrow=True)
d.text(758, 85, "Q", bold=True)
CY = 225
d.line([(405, CY), (655, CY), (655, 140)], arrow=True)
d.line([(485, CY), (485, 192)])
d.line([(485, 172), (485, 140)], arrow=True)
d.node(485, CY, r=3.5, fill=INK)
d.shapes.append(f'<path d="M472 196 H498 L485 174 Z" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
d.node(485, 169, r=5)
d.text(382, CY, "clock", bold=True)
d.text(504, 184, "open while clock = 0", size=13, anchor="start")
d.text(664, 208, "open while", size=13, anchor="start")
d.text(664, 225, "clock = 1", size=13, anchor="start")
d.save(__file__)
