"""Why a knot at 0.9 c seems to move at 2.1 c: positions drawn to scale in light-years for a
knot moving at arccos(0.9) = 25.8 degrees to the line of sight for 10 years.
Used by the page blazars-and-superluminal-motion."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY

beta, T = 0.9, 10
th = math.acos(beta)
k = 52                       # pixels per light-year
x0, y0 = 70, 285
P = lambda x, y: (x0 + k * x, y0 - k * y)
bx, by = beta * T * math.cos(th), beta * T * math.sin(th)
d = Diagram(800, 400)
d.line([P(0, 0), P(bx, by)], color=OCHRE, lw=4)
d.line([P(0, 0), P(T, 0)], color=BLUE, lw=2, arrow=True)
d.line([P(bx, by), P(bx, 0)], color=GREY, dash="5 4")
d.line([P(T, by + .5), P(T, -.45)], color=BLUE, dash="2 4")
d.line([P(bx, by), P(T + 2.6, by)], color=RED, lw=2, arrow=True)
d.line([P(T, 0), P(T + 2.6, 0)], color=BLUE, lw=2, arrow=True)
d.node(*P(0, 0), r=7, fill=INK)
d.node(*P(bx, by), r=7, fill=INK)
x, y = P(0, 0)
d.text(x - 10, y + 24, "A: first flash, year 0", anchor="start")
x, y = P(bx, by)
d.text(x, y - 22, "B: second flash, year 10")
x, y = P(bx / 2, by / 2)
d.text(x - 20, y - 16, "knot moves 9 ly at 0.9 c", anchor="end", color="#8a5a12")
d.text(P(1.75, 0)[0], y0 - 13, "26°", size=13)
x, y = P(bx, by / 2)
d.text(x - 8, y + 12, "3.9 ly across the sky", anchor="end")
x, y = P(T, -.28)
d.text(P(5.6, 0)[0], y0 + 24, "first flash has gone 10 ly", color=BLUE)
d.line([P(bx, -.95), P(T, -.95)], lw=1.5)
for q in (bx, T):
    d.line([P(q, -.85), P(q, -1.05)])
d.text(P((bx + T) / 2, 0)[0], y0 + 70, "lead 1.9 ly", bold=True)
d.text(P(T + 1.35, 0)[0], y0 - 100, "to the", size=13)
d.text(P(T + 1.35, 0)[0], y0 - 83, "observer", size=13)
d.text(400, 385, "Seen from afar: 3.9 light-years in 1.9 years, or 2.1 c", size=15)
d.save(__file__)
