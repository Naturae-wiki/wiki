"""Left and centre: a coronal loop straightened out between its two footpoints, with strands braided by slow
footpoint motion (reconnection heating) and with a transverse wave launched by fast motion (wave heating).
Right: energy fluxes on a logarithmic scale, with the values quoted and sourced on the page.
Used by solar-physics/solar-atmosphere/coronal-heating-problem."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

d = Diagram(860, 400)
top, bot = 80, 310
for x0, title, sub in ((20, "Slow stressing", "strands braid"), (210, "Fast shaking", "waves travel along")):
    d.text(x0 + 75, 18, title, bold=True, size=15)
    d.text(x0 + 75, 40, sub)
    d.box(x0, top - 16, 150, 16, fill=PALE["grey"])
    d.box(x0, bot, 150, 16, fill=PALE["grey"])
n = 44
for amp, col, w in ((28, BLUE, 2.2), (-28, GREEN, 2.2)):
    pts = [(95 + amp * math.cos(3 * math.pi * i / n), top + (bot - top) * i / n) for i in range(n + 1)]
    d.line(pts, color=col, lw=w)
for k in range(3):   # crossings of the two strands
    y = top + (bot - top) * (2 * k + 1) / 6
    d.node(95, y, r=8, fill="none", stroke=RED, lw=2)
d.text(129, top + (bot - top) / 6, "current", color=RED, anchor="start", size=13)
d.text(129, top + (bot - top) / 6 + 16, "sheet", color=RED, anchor="start", size=13)
d.line([(70, 342), (120, 342)], arrow=True)
d.text(95, 360, "longer than the", size=13)
d.text(95, 377, "Alfvén crossing time", size=13)
for x in (250, 285, 320):
    d.line([(x + 11 * math.sin(4 * math.pi * i / n), top + (bot - top) * i / n) for i in range(n + 1)], color=BLUE, lw=2.2)
d.line([(348, 250), (348, 150)], arrow=True)
d.line([(262, 342), (310, 342)], arrow=True)
d.line([(310, 342), (262, 342)], arrow=True)
d.text(285, 360, "shorter than the", size=13)
d.text(285, 377, "Alfvén crossing time", size=13)

x0, w = 420, 410
u = lambda f: x0 + w * (math.log10(f) - 1.5) / 6.5
d.text(x0 + w / 2, 18, "Energy flux (W/m²)", bold=True, size=15)
rows = [("sunlight from the photosphere", 6.3e7, 6.3e7, OCHRE), ("magnetic, photospheric flux tubes", 1e6, 1e6, BLUE),
        ("needed by the chromosphere", 1e3, 1e4, RED), ("needed by the active corona", 2e3, 1e4, RED),
        ("needed by the quiet corona", 3e2, 3e2, RED), ("waves seen in the quiet corona", 1e2, 1e2, BLUE)]
base = 350
for k in range(2, 9):
    d.line([(u(10**k), 40), (u(10**k), base)], color="#d8d2cb", lw=1)
    d.text(u(10**k), base + 15, "10" + "⁰¹²³⁴⁵⁶⁷⁸"[k], size=13)
d.line([(x0, base), (x0 + w, base)])
for i, (lab, lo, hi, col) in enumerate(rows):
    y = 74 + i * 48
    if hi > lo:
        d.box(u(lo), y - 6, u(hi) - u(lo), 12, fill=col, stroke=col)
    else:
        d.node(u(lo), y, r=6, fill=col, stroke=col)
    if lo > 1e5:
        d.text(u(hi) + 8, y - 19, lab, anchor="end", size=13)
    else:
        d.text(u(hi) + 12, y, lab, anchor="start", size=13)
d.save(__file__)
