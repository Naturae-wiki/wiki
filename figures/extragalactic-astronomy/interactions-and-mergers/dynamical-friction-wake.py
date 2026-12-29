"""Dynamical friction. Left: computed hyperbolic paths of light stars streaming past a massive body,
in the frame of the body; lengths in units of b90 = GM/V^2. The paths converge behind it and form a
wake. Right: strength of the drag against speed for a Maxwellian background, G(X)/X^2 with
G = erf X - 2X exp(-X^2)/sqrt(pi), scaled to its maximum, and its two limiting laws.
Used by content/extragalactic-astronomy/interactions-and-mergers/dynamical-friction.md
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, PALE

d = Diagram(780, 360)
X0, Y0, S = 170, 190, 11.5


def path(b):
    """Leapfrog in units G = M = V = 1, started at x = -400 so that b is the impact parameter."""
    x, y, vx, vy, pts = -400.0, b, 1.0, 0.0, []
    while x < 14 and abs(y) < 60:
        r = math.hypot(x, y)
        h = 0.02 * min(r, 20)
        vx -= h / 2 * x / r**3; vy -= h / 2 * y / r**3
        x += h * vx; y += h * vy
        r = math.hypot(x, y)
        vx -= h / 2 * x / r**3; vy -= h / 2 * y / r**3
        if x > -13 and (not pts or math.hypot(x - pts[-1][0], y - pts[-1][1]) > 0.7):
            pts.append((x, y))
    return pts


d.text(20, 20, "(a) Stars deflected into a wake", bold=True, anchor="start")
d.shapes.append(f'<path d="M{X0 + 12} {Y0 - 5} L{X0 + 160} {Y0 - 34} L{X0 + 160} {Y0 + 34} L{X0 + 12} {Y0 + 5} Z" fill="{PALE["red"]}" fill-opacity="0.8"/>')
for b in (4.5, 6, 7.5, 9, 10.5):
    for s in (1, -1):
        p = [(X0 + S * x, Y0 - s * S * y) for x, y in path(b) if abs(y) < 11.5]
        d.line(p, color=BLUE, lw=1.3)
        k = 6
        d._head(*p[k], math.atan2(p[k][1] - p[k - 1][1], p[k][0] - p[k - 1][0]), BLUE, 8)
d.node(X0, Y0, r=9, fill=INK)
d.line([(X0 - 14, Y0), (X0 - 78, Y0)], lw=2.5, arrow=True)
d.text(X0 - 50, Y0 + 17, "velocity of M", size=12)
d.text(X0 + 118, Y0, "wake", color=RED)
d.text(X0, 346, "paths seen from the body M", size=13)

g = lambda x: math.erf(x) - 2 * x * math.exp(-x * x) / math.sqrt(math.pi)
f = lambda x: g(x) / x**2
top = max(f(i / 1000) for i in range(100, 3000))
at = d.axes(450, 300, 300, 230, [(i / 4, str(i)) for i in range(5)], [(0, "0"), (0.5 / 1.2, "0.5"), (1 / 1.2, "1")],
            "speed of the body / (√2 σ)", "drag, relative to its maximum")
d.text(410, 20, "(b) Drag against speed", bold=True, anchor="start")
d.line([at(x / 4, f(x) / top / 1.2) for x in [0.02] + [i / 20 for i in range(1, 81)]], color=RED, lw=3)
d.line([at(x / 4, 4 * x / (3 * math.sqrt(math.pi)) / top / 1.2) for x in (0, 0.6)], color=GREEN, dash="6 4", lw=2)
d.line([at(x / 4, 1 / x**2 / top / 1.2) for x in [1.41 + i * 0.1 for i in range(26)]], color=BLUE, dash="2 4", lw=2)
d.text(*at(0.035, 0.95), "grows", color=GREEN, size=13, anchor="start")
d.text(*at(0.035, 0.88), "as v", color=GREEN, size=13, anchor="start")
d.text(*at(0.47, 0.88), "falls as 1/v²", color=BLUE, anchor="start", size=13)
d.save(__file__)
