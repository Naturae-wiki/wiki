"""Schematic vertical cut through a sunspot: field lines nearly vertical in the umbra and inclined in the
penumbra, the depressed visible surface, and convection rolls that exist only outside. Not to scale.
Used by sunspots.md."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

W, C, TOP, BOT, Y0 = 760, 380, 78, 392, 210
UMB, PEN, DIP = 70, 165, 48                       # half widths and depression, pixels
d = Diagram(W, 430)


def surface(x):
    r = abs(x - C)
    if r <= UMB:
        return Y0 + DIP
    if r >= PEN:
        return Y0
    return Y0 + DIP * 0.5 * (1 + math.cos(math.pi * (r - UMB) / (PEN - UMB)))


xs = list(range(20, W - 19, 6)) + [W - 20]
pts = [(x, surface(x)) for x in xs]
path = " L".join(f"{x:.0f} {y:.1f}" for x, y in pts)
d.lines.append(f'<path d="M20 {BOT} L{path} L{W - 20} {BOT} Z" fill="{PALE["ochre"]}"/>')
d.line(pts, lw=3)

# field lines: footpoint s in (-1, 1), spreading upwards
for s in (-0.95, -0.72, -0.48, -0.24, 0, 0.24, 0.48, 0.72, 0.95):
    line = []
    for k in range(25):
        y = BOT - k * (BOT - TOP) / 24
        u = max(0, (Y0 + DIP + 35 - y) / 100)
        x = C + s * 100 * (1 + 0.42 * u ** 1.7 * (0.35 + abs(s) ** 1.5 * 1.5))
        line.append((x, y))
    d.line(line, color=BLUE, lw=1.6, arrow=True)

# convection rolls outside
for x0, sg in ((75, 1), (150, -1), (610, 1), (685, -1)):
    a = [(x0 + 24 * math.cos(t), 292 + 48 * math.sin(t)) for t in [sg * (0.3 + i * 5.5 / 16) for i in range(17)]]
    d.line(a, color=RED, lw=2, arrow=True)

d.line([(C - 25, Y0), (C + 25, Y0)], color=GREY, dash="4 3")
d.line([(C + 14, Y0 + 3), (C + 14, Y0 + DIP - 4)], color=INK, arrow=True)
for a, b, t in ((C - PEN, C - UMB, "penumbra"), (C - UMB, C + UMB, "umbra"), (C + UMB, C + PEN, "penumbra")):
    d.line([(a, 42), (a, 54)]), d.line([(b, 42), (b, 54)]), d.line([(a, 48), (b, 48)])
    d.text((a + b) / 2, 28, t, size=15, bold=t == "umbra")
d.text(20, 190, "visible surface", anchor="start")
d.text(112, 362, "convection", color=RED)
d.text(648, 362, "convection", color=RED)
d.text(C, 412, "strong vertical field: convection suppressed", size=14)
d.text(740, 150, "field lines", color=BLUE, anchor="end")
d.text(740, 190, "granulation", anchor="end")
d.save(__file__)
