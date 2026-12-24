"""Approximate first and last ages of the main kinds of evidence around the start of the Cambrian.

Rounded ages in Ma. Used by content/evolutionary-biology/history-of-life/cambrian-explosion.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 330)
x = lambda ma: 200 + (580 - ma) * 4.4
y0, y1 = 48, 270
for a, b, name, c in [(580, 539, "Ediacaran", "#e8e0d0"), (539, 487, "Cambrian", "#dbe5ea")]:
    fig.rect(x(a), 18, x(b) - x(a), 26, fill=c, stroke=INK, width=1)
    fig.text((x(a) + x(b)) / 2, 36, name, 14, weight="bold")
fig.line(x(539), 44, x(539), y1, INK, 1.2, "4 4")
ROWS = [("Ediacaran soft bodies", 575, 539, False, OCHRE), ("Small shells and spines", 535, 487, True, BLUE),
        ("Arthropod traces", 537, 487, True, GREEN), ("Trilobites", 521, 487, True, RED)]
for i, (name, a, b, go, c) in enumerate(ROWS):
    y = 72 + 38 * i
    fig.text(190, y + 5, name, 14, anchor="end")
    fig.rect(x(a), y - 8, x(b) - x(a), 16, fill=c, stroke="none")
    if go:
        fig.arrow(x(b), y, x(b) + 20, y, c, 2.5)
    fig.text(x(a) - 5, y + 5, str(a), 13, anchor="end", box=True) if go else None
y = 72 + 38 * 4 + 8
fig.text(190, y + 5, "Exceptional deposits", 14, anchor="end")
for a, name in [(518, "Chengjiang"), (508, "Burgess Shale")]:
    fig.circle(x(a), y, 6, fill=INK)
fig.text(x(518) - 12, y + 5, "Chengjiang", 13, anchor="end")
fig.text(x(508) + 12, y + 5, "Burgess Shale", 13, anchor="start")
fig.line(x(580), y1, x(487), y1)
for m in range(580, 489, -20):
    fig.line(x(m), y1, x(m), y1 + 6)
    fig.text(x(m), y1 + 22, str(m), 13)
fig.text(x(534), y1 + 45, "age (Ma)", 13)
fig.save(__file__)
