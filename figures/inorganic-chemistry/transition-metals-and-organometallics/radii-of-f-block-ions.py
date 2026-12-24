"""Six-coordinate radii of the M3+ ions of the lanthanides and actinides against the number of f electrons.

Shannon radii in pm, from the mendeleev package. Used by
content/inorganic-chemistry/transition-metals-and-organometallics/lanthanides-and-actinides.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

LN = "La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu".split()
R = [103.2, 101.0, 99.0, 98.3, 97.0, 95.8, 94.7, 93.8, 92.3, 91.2, 90.1, 89.0, 88.0, 86.8, 86.1]
AN = [(0, 'Ac', 112.0), (2, 'Pa', 104.0), (3, 'U', 102.5), (4, 'Np', 101.0), (5, 'Pu', 100.0), (6, 'Am', 97.5), (7, 'Cm', 97.0), (8, 'Bk', 96.0), (9, 'Cf', 95.0), ]
Y3 = 90.0
UP = (8, 9, 10, 13, 14)                                # labels placed above the point

fig = Svg(660, 380, font=13)
X = lambda n: 80 + 39 * n
Y = lambda r: 320 - 9.6 * (r - 85)
fig.line(60, 40, 60, 320)
fig.line(60, 320, 645, 320)
for r in (85, 90, 95, 100, 105, 110):
    fig.line(55, Y(r), 60, Y(r))
    fig.text(50, Y(r) + 5, str(r), 13, anchor="end")
fig.text(20, 24, "radius of M^{3+} (six neighbours), pm", 13, anchor="start")
for n in range(15):
    fig.line(X(n), 320, X(n), 325)
    fig.text(X(n), 341, str(n), 13)
fig.text(350, 366, "number of f electrons in M^{3+}", 13)
fig.line(60, Y(Y3), 645, Y(Y3), INK, 1.3, "3 5")
fig.text(68, Y(Y3) - 7, "yttrium, Y^{3+}: 90.0 pm", 13, anchor="start")
fig.path([(X(n), Y(r)) for n, r in enumerate(R)], BLUE, 2)
for n, (s, r) in enumerate(zip(LN, R)):
    fig.circle(X(n), Y(r), 4.5, BLUE, BLUE)
    fig.text(X(n) + (5 if n in UP else -3), Y(r) + (-10 if n in UP else 21), s, 13, BLUE)
fig.path([(X(n), Y(r)) for n, s, r in AN], RED, 2, "6 4")
for n, s, r in AN:
    fig.rect(X(n) - 4.5, Y(r) - 4.5, 9, 9, "#ffffff", RED, 2)
    fig.text(X(n) + 6, Y(r) - 11, s, 13, RED)
fig.text(250, 90, "actinides, 5f (squares, dashed)", 13, RED, "start")
fig.text(460, 180, "lanthanides, 4f (circles)", 13, BLUE, "start")
fig.save(__file__)
