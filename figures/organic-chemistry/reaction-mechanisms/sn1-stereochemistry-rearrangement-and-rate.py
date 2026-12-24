"""Row 1: hydrolysis of (R)-3-chloro-3-methylhexane through a flat cation, attacked from both faces.
Row 2: 1,2 hydride shift in the cation from 2-bromo-3-methylbutane. Row 3: rate divided by k1[RX] against [Nu] from the
steady state, 1/(1 + r[X-]/[Nu]) with r = k-1/k2 = 2, for [X-] = 0 and 0.2 mol/L.
Used by organic-chemistry/reaction-mechanisms/sn1-reaction."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 640)
S = 42
RULE = "#d0c7ba"


def centre(x, y, s, label):
    """Tetrahedral carbon, X on the right (s = 1) or left (s = -1); ethyl up, propyl in front, methyl behind."""
    lab = label if s > 0 else "<" + label[::-1] if label == "OH" else label
    return fig.molecule([("", 0, 0), (lab, 1.05 * s, 0), ("C_2H_5", -0.35 * s, 0.95), ("CH_3" if s < 0 else "<H_3C", -0.95 * s, -0.2),
                         ("C_3H_7", -0.5 * s, -0.95)], [(0, 1, 1), (0, 2, 1), (0, 3, "hash"), (0, 4, "wedge")], x, y, scale=S)


fig.text(330, 22, "A flat cation can be attacked from both faces", 15, weight="bold")
centre(80, 130, 1, "Cl")
fig.text(66, 216, "R", 15, weight="bold")
fig.arrow(134, 128, 194, 128)
fig.text(164, 118, "slow", 13, italic=True)
fig.text(164, 146, "− Cl^−", 13)
cx, cy = 300, 128
for s in (-1, 1):
    pts = [(cx + s * 46 * (1 - cos(t)) / 2, cy + 13 * sin(t) * (1 - cos(t)) / 1.3) for t in [2 * pi * k / 12 for k in range(13)]]
    fig.path(pts, RED, 1.5, "4 3")
fig.molecule([("", 0, 0), ("C_2H_5", 0, 1), ("CH_3", 0.42, -0.85), ("<H_7C_3", -0.42, -0.85)], [(0, 1, 1), (0, 2, "hash"), (0, 3, "wedge")],
             cx, cy + 3, scale=S)
fig.text(cx + 33, cy - 13, "+", 17, RED, weight="bold")
fig.text(cx - 80, cy + 5, "H_2O", 15, BLUE)
fig.text(cx + 82, cy + 5, "H_2O", 15, BLUE)
fig.curved(cx - 76, cy - 12, cx - 48, cy - 42, cx - 24, cy - 12, BLUE)
fig.curved(cx + 76, cy + 14, cx + 48, cy + 44, cx + 24, cy + 12, BLUE)
fig.text(cx, 202, "flat cation", 13)
fig.arrow(416, 108, 468, 88)
fig.arrow(416, 148, 468, 168)
fig.text(440, 84, "− H^+", 13)
fig.text(440, 186, "− H^+", 13)
centre(540, 78, -1, "OH")
fig.text(620, 44, "S", 15, weight="bold")
fig.text(620, 61, "inverted", 13)
centre(546, 178, 1, "OH")
fig.text(620, 142, "R", 15, weight="bold")
fig.text(620, 159, "retained", 13)

fig.line(14, 232, 646, 232, RULE, 1)
fig.text(330, 256, "A hydride shift gives a more stable cation", 15, weight="bold")
Y = 322
# CH3-CHBr-CH(CH3)2
fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0), ("", 2.6, 0.5), ("Br", 0.87, 1.4), ("", 1.73, -1)],
             [(0, 1, 1), (1, 2, 1), (2, 3, 1), (1, 4, 1), (2, 5, 1)], 74, Y, scale=30)
fig.arrow(128, Y, 176, Y)
fig.text(152, Y - 10, "− Br^−", 13)
q = fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0), ("", 2.65, -0.4), ("", 1.73, -1), ("H", 2.15, 0.95)],
                 [(0, 1, 1), (1, 2, 1), (2, 3, 1), (2, 4, 1), (2, 5, 1)], 232, Y + 4, scale=33)
fig.text(q[1][0] - 6, q[1][1] - 8, "+", 17, RED, weight="bold")
mx, my = (q[2][0] + q[5][0]) / 2, (q[2][1] + q[5][1]) / 2
fig.curved(mx - 3, my + 1, q[2][0] - 6, q[1][1] - 26, q[1][0] + 7, q[1][1] - 4)
fig.text(232, Y + 58, "secondary", 13)
fig.arrow(300, Y, 344, Y)
q = fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0), ("", 2.6, 0.5), ("", 1.73, -1)],
                 [(0, 1, 1), (1, 2, 1), (2, 3, 1), (2, 4, 1)], 402, Y + 4, scale=33)
fig.text(q[2][0], q[2][1] - 9, "+", 17, RED, weight="bold")
fig.text(402, Y + 58, "tertiary", 13)
fig.arrow(462, Y, 520, Y)
fig.text(491, Y - 10, "+ H_2O", 13)
fig.text(491, Y + 20, "− H^+", 13)
fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0), ("", 2.6, 0.5), ("", 1.3, -0.95), ("OH", 2.3, -0.85)],
             [(0, 1, 1), (1, 2, 1), (2, 3, 1), (2, 4, 1), (2, 5, 1)], 580, Y + 4, scale=30)
fig.text(580, Y + 58, "2-methylbutan-2-ol", 13)

fig.line(14, 398, 646, 398, RULE, 1)
fig.text(330, 422, "The rate stops depending on the nucleophile", 15, weight="bold")
x0, x1, yt, yb = 90, 400, 446, 590


def P(n, v):
    return x0 + (x1 - x0) * n / 2, yb - (yb - yt) * v / 1.1


fig.line(x0, yt - 4, x0, yb)
fig.line(x0, yb, x1, yb)
for v in (0, 0.5, 1):
    fig.line(x0 - 4, P(0, v)[1], x0, P(0, v)[1])
    fig.text(x0 - 8, P(0, v)[1] + 5, f"{v:g}", 13, anchor="end")
for n in (0, 1, 2):
    fig.line(P(n, 0)[0], yb, P(n, 0)[0], yb + 4)
    fig.text(P(n, 0)[0], yb + 19, f"{n:g}", 13)
fig.raw(f'<text transform="translate(44 {(yt + yb) / 2:.0f}) rotate(-90)" font-size="13" fill="{INK}" text-anchor="middle">rate / k₁[RX]</text>')
fig.text((x0 + x1) / 2, 630, "[Nu], mol/L", 13)
fig.path([P(0.012, 1), P(2, 1)], INK, 2.2)
fig.path([P(2 * k / 24, (2 * k / 24) / (2 * k / 24 + 0.4)) for k in range(25)], RED, 2.2, "7 4")
fig.path([P(0, 0), P(1.375, 1.1)], BLUE, 1.8, "2 4")
fig.text(x1 + 12, P(2, 1)[1] + 1, "SN1, no X^− added", 13, INK, "start")
fig.text(x1 + 12, P(2, 0.833)[1] + 7, "SN1 with 0.2 mol/L of X^−", 13, RED, "start")
fig.text(P(0.8, 0)[0], P(0, 0.5)[1], "SN2: proportional to [Nu]", 13, BLUE, "start")
fig.save(__file__)
