"""Frictionless descent from rest along three curves joining the same two points.

A bead falls 1 m while moving 2 m sideways along a straight line, a circular arc that starts
vertically, and the cycloid that solves the Euler-Lagrange equation. Markers show the bead every
0.2 s; the total times are computed here.
Used by content/analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/variational-and-asymptotic-methods/brachistochrone-race.py
"""
from math import asin, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 345
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def line(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def marker(kind, x, y, color):
    """Circle, square or triangle, so that colour is never the only cue."""
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - 3.8:.1f}" y="{y - 3.8:.1f}" width="7.6" height="7.6" fill="{color}"/>')
    else:
        path(f"M{x:.1f} {y - 5:.1f}l4.8 8.4h-9.6z", color, 1, "", color)


G = 9.81          # m/s^2
A, D = 2.0, 1.0   # sideways distance and drop, m


def root(f, a, b):
    """Bisection."""
    for _ in range(80):
        c = (a + b) / 2
        a, b = (c, b) if (f(c) > 0) == (f(a) > 0) else (a, c)
    return a


THETA = root(lambda t: (t - sin(t)) / (1 - cos(t)) - A / D, 0.5, 6)
R = D / (1 - cos(THETA))          # radius of the rolling circle
ARC = pi - asin(D / 1.25)         # angle swept on the arc of radius 1.25 m centred at (1.25, 0)


def cycloid(t):
    q = THETA * t
    return R * (q - sin(q)), R * (1 - cos(q))


def arc(t):
    return 1.25 * (1 - cos(ARC * t)), 1.25 * sin(ARC * t)


def straight(t):
    return A * t, D * t


def schedule(curve, n=6000):
    """Times and points along the curve; parameter u^2 clusters points at the start."""
    t, pts, (x0, y0) = 0.0, [(0.0, 0.0, 0.0)], curve(0)
    for i in range(1, n + 1):
        x, y = curve((i / n) ** 2)
        t += 2 * sqrt((x - x0) ** 2 + (y - y0) ** 2) / (sqrt(2 * G * y) + sqrt(2 * G * y0))
        pts.append((t, x, y)); x0, y0 = x, y
    return pts


def px(x): return 50 + 235 * x
def py(y): return 34 + 200 * y / 0.851

path(f"M{px(0)} {py(0)}H{px(2.1):.1f}M{px(0)} {py(0)}V{py(1.27):.1f}", INK, 0.8)
text(px(2.1), py(0) - 8, f'{it("x")} (m)', "end")
text(px(0) + 6, py(1.27), f'{it("y")} (m), downwards')
for v in (1, 2):
    path(f"M{px(v)} {py(0)}v-4"); text(px(v), py(0) - 8, v, "middle") if v == 1 else None
path(f"M{px(0)} {py(1)}h-4"); text(px(0) - 8, py(1) + 4, 1, "end")
CURVES = [("straight line", straight, INK, "square", "7 4"), ("circular arc", arc, BLUE, "triangle", "2 4"),
          ("cycloid", cycloid, RED, "circle", "")]
rows = []
for name, curve, color, kind, dash in CURVES:
    line([(px(curve(i / 40)[0]), py(curve(i / 40)[1])) for i in range(41)], color, 2.2, dash)
    pts = schedule(curve)
    rows.append((name, pts[-1][0], color, kind, dash))
    for k in range(1, 6):
        hit = next((p for p in pts if p[0] >= 0.2 * k), None)
        if hit:
            marker(kind, px(hit[1]), py(hit[2]), color)
for x, y, s, dx in ((0, 0, "A", -12), (A, D, "B", 14)):
    out.append(f'<circle cx="{px(x)}" cy="{py(y):.1f}" r="5" fill="white" stroke="{INK}" stroke-width="1.5"/>')
    text(px(x) + dx, py(y) + 4, s, "middle", INK, ' font-weight="bold"')
text(560, 60, "time from A to B", "start", INK, ' font-size="11"')
for i, (name, t, color, kind, dash) in enumerate(rows):
    y = 82 + 38 * i
    path(f"M560 {y}h34", color, 2.2, dash); marker(kind, 577, y, color)
    text(560, y + 17, f"{name}", "start", color, ' font-size="11"'); text(602, y + 4, f"{t:.3f} s", "start", color)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
