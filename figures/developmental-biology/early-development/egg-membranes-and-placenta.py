"""The four extraembryonic membranes in a hen's egg (about the middle of incubation) and in a human pregnancy
(about two months), schematic and not to scale. Used by developmental-biology/early-development/extraembryonic-membranes.
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 430, font=13)


def oval(cx, cy, a, b, egg=0.0, n=40, t0=0.0, t1=2 * pi):
    """Closed oval; egg > 0 makes the right end more pointed."""
    return [(cx + a * cos(t), cy + b * sin(t) * (1 - egg * cos(t))) for t in (t0 + (t1 - t0) * i / n for i in range(n + 1))]


def embryo(x, y, s):
    """Curved body and round head."""
    c, d = cos(0.75), sin(0.75)
    body = [(x + 0.12 * s + c * u - d * v, y + 0.25 * s + d * u + c * v)
            for u, v in oval(0, 0, 0.62 * s, 0.3 * s, n=24)]
    fig.path(body, color=INK, width=1.5, fill="#e9dccb", close=True)
    fig.circle(x - 0.42 * s, y - 0.3 * s, 0.42 * s, fill="#e9dccb", stroke=INK)


# hen's egg
fig.text(165, 24, "Hen's egg", size=15, weight="bold")
cx, cy = 165, 205
fig.path(oval(cx, cy, 140, 106, 0.12), color=INK, width=5, close=True)
fig.path(oval(cx - 4, cy, 127, 95, 0.12), color=GREEN, width=3, close=True)                     # chorion
fig.path(oval(cx + 38, cy + 20, 60, 40), color=OCHRE, width=3, fill="#f6e7bd", close=True)       # yolk sac
fig.path(oval(cx - 52, cy + 2, 44, 42), color=BLUE, width=3, fill="#e3edf3", close=True)         # amnion
embryo(cx - 52, cy - 2, 30)
# allantois: flattened sac under the chorion
top = oval(cx - 4, cy, 120, 88, 0.12, 24, 1.12 * pi, 1.9 * pi)
low = oval(cx - 4, cy + 4, 104, 62, 0.12, 24, 1.9 * pi, 1.12 * pi)
fig.path(top + low, color=RED, width=2.5, dash="6 3", fill="#f5e3df", close=True)
fig.line(cx - 40, cy + 20, cx - 20, cy + 24, color=OCHRE, width=4)
fig.line(cx - 38, cy + 8, cx + 12, cy - 54, color=RED, width=3)

# human
fig.text(495, 24, "Human pregnancy", size=15, weight="bold")
hx, hy = 495, 220
fig.path(oval(hx, hy, 128, 96), color=GREEN, width=3, close=True)                                # chorion
fig.path(oval(hx, hy + 8, 104, 76), color=BLUE, width=3, fill="#e3edf3", close=True)             # amnion
embryo(hx, hy + 24, 44)
fig.path([(hx - 84, 100)] + [(hx - 84 + 168 * i / 20, 68) for i in range(21)] + [(hx + 84, 100)], color="none", width=0, fill="#f3dcd6")
fig.line(370, 66, 620, 66, width=5)
for i in range(9):                                                                                # villi
    x = hx - 72 + 18 * i
    y = hy - 96 * (1 - ((x - hx) / 128) ** 2) ** 0.5
    fig.line(x, y, x, 84, color=GREEN, width=5)
    fig.line(x, y + 2, x, 88, color=RED, width=1.6)
fig.line(hx + 14, hy + 42, hx + 60, hy - 4, color=RED, width=6)
fig.line(hx + 60, hy - 4, hx + 40, hy - 88, color=RED, width=6)
fig.circle(hx + 113, hy - 18, 8, fill="#f6e7bd", stroke=OCHRE, width=2.5)
fig.text(495, 54, "wall of the uterus")
fig.text(588, 92, "maternal", anchor="start", color=RED)
fig.text(588, 108, "blood", anchor="start", color=RED)

# numbered marks
def mark(x, y, n):
    fig.circle(x, y, 9, fill="#ffffff", stroke=INK, width=1.2)
    fig.text(x, y + 4.5, str(n), weight="bold")


for x, y, n in ((75, 188, 1), (290, 207, 2), (222, 230, 3), (170, 133, 4), (407, 250, 1), (367, 220, 2),
                (640, 180, 3), (560, 180, 4)):
    mark(x, y, n)
fig.arrow(631, 184, 618, 196, width=1.2)
for i, (c, a, b) in enumerate(((BLUE, "amnion:", "fluid around the embryo"), (GREEN, "chorion:", "outermost membrane, exchange"),
                               (OCHRE, "yolk sac:", "large with yolk, small in humans"),
                               (RED, "allantois:", "waste sac; vessels to shell or placenta"))):
    x, y = (20, 345 + 34 * (i // 2)) if i % 2 == 0 else (330, 345 + 34 * (i // 2))
    mark(x + 9, y, i + 1)
    fig.text(x + 26, y + 5, a, color=c, weight="bold", anchor="start")
    fig.text(x + 98, y + 5, b, anchor="start")
fig.text(330, 418, "Schematic, not to scale")
fig.save(__file__)
