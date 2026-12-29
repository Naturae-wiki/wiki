"""Organiser graft in an amphibian gastrula and a model of it: free BMP around the embryo with one organiser
and with two, from 1:1 binding of BMP by an antagonist that falls off exponentially from its source.
Used by developmental-biology/patterning-and-differentiation/embryonic-induction.
"""
import sys
from math import cos, exp, log, pi, radians, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

B, K, A0, LAM, T = 1.0, 0.1, 4.0, 25.0, 0.3     # nmol/L, nmol/L, nmol/L, degrees, threshold (nmol/L)


def free(a):
    s = B - a - K
    return (s + sqrt(s * s + 4 * K * B)) / 2


def antagonist(x, sources):
    return sum(A0 * exp(-min(abs(x - c), 360 - abs(x - c)) / LAM) for c in sources)


def edge(sources):
    lo, hi = 0.0, 90.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if free(antagonist(m, sources)) < T else (lo, m)
    return lo


a_t = B - T + K * (B - T) / T
print("A at threshold", a_t, "analytic edge", LAM * log(A0 / a_t), "edges", edge([0]), edge([0, 180]))
print("free at 0, 90, 180:", [round(free(antagonist(x, [0])), 3) for x in (0, 90, 180)])
for f in (0.5, 2):
    print("A0 x", f, LAM * log(f * A0 / a_t))

fig = Svg(660, 470, font=13)
fig.text(160, 22, "Normal gastrula", size=14, weight="bold")
fig.text(500, 22, "With a second organiser grafted", size=14, weight="bold")
for x0, two in ((160, False), (500, True)):
    y0, r = 122, 62
    e = edge([0, 180] if two else [0])
    fig.circle(x0, y0, r, stroke=GREEN, width=3)
    for c in ([0, 180] if two else [0]):       # angle 0 = dorsal, drawn on the right
        arc = [radians(c - e + 2 * e * i / 24) for i in range(25)]
        fig.path([(x0 + r * cos(t), y0 - r * sin(t)) for t in arc], color=BLUE, width=10)
        q = (x0 + (r - 17) * cos(radians(c)), y0)
        fig.rect(q[0] - 7, q[1] - 13, 14, 26, fill=RED if c == 0 else "#ffffff", stroke=RED, width=2.5, rx=4)
    fig.text(x0 + 76, y0 + 5, "dorsal", anchor="start")
    fig.text(x0 - 76, y0 + 5, "ventral", anchor="end")
fig.text(163, 118, "organiser", color=RED, anchor="middle")
fig.text(484, 118, "graft", color=RED)
fig.text(518, 140, "host", color=RED)
fig.text(330, 62, "epidermis", color=GREEN)
fig.arrow(296, 60, 187, 63, width=1.2, color=GREEN)
fig.text(330, 172, "neural plate", color=BLUE)
fig.arrow(290, 166, 224, 146, width=1.2, color=BLUE)
fig.arrow(371, 166, 434, 146, width=1.2, color=BLUE)
# graph
X0, X1, Y0, Y1 = 80, 630, 420, 236
px = lambda x: X0 + (x + 90) / 360 * (X1 - X0)
py = lambda v: Y0 - v * (Y0 - Y1)
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for v in (0, 0.5, 1):
    fig.line(X0 - 5, py(v), X0, py(v))
    fig.text(X0 - 9, py(v) + 5, f"{v:g}", anchor="end")
for d, lab in ((-90, "−90°"), (0, "0° dorsal"), (90, "90°"), (180, "180° ventral")):
    fig.line(px(d), Y0, px(d), Y0 + 5)
    fig.text(px(d), Y0 + 20, lab)
fig.text((X0 + X1) / 2, Y0 + 42, "position around the embryo")
fig.text(X0 - 40, Y1 - 14, "free BMP (nmol/L)", anchor="start")
xs = [-90 + 360 * i / 90 for i in range(91)]
fig.line(X0, py(T), X1, py(T), color=OCHRE, dash="3 4")
fig.path([(px(x), py(free(antagonist(x % 360, [0])))) for x in xs], color=GREEN, width=2.4)
fig.path([(px(x), py(free(antagonist(x % 360, [0, 180])))) for x in xs], color=RED, width=2.4, dash="7 4")
fig.text(px(180), py(T) - 7, "threshold 0.3", color=OCHRE)
fig.text(px(180), py(0.86), "one organiser", color=GREEN)
fig.text(px(90), py(0.52), "two organisers", color=RED)
fig.save(__file__)
