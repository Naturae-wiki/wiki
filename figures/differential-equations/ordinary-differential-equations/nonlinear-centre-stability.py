"""When linearisation is inconclusive: two systems with the same linear centre at the origin.

System s = -1:  x' = -y - x^3, y' = x - y^3  (the origin is asymptotically stable)
System s = +1:  x' = -y + x^3, y' = x + y^3  (the origin is unstable)
Both linearise to x' = -y, y' = x, whose orbits are circles. Left: phase-plane orbits, the stable
one from (1, 0) for 0 <= t <= 30, the unstable one from (0.2, 0) until it reaches radius 0.9, and the
linear circle through (1, 0). Right: the distance r(t) from the origin for both (lines), with the
averaged prediction r = (r0^-2 - 3 s t / 2)^(-1/2) (markers).
Used by content/differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/ordinary-differential-equations/nonlinear-centre-stability.py
"""
from math import hypot, cos, sin, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
DT = 0.01


def f(x, y, s):
    return -y + s * x**3, x + s * y**3


def rk4(x, y, s):
    k1 = f(x, y, s)
    k2 = f(x + DT / 2 * k1[0], y + DT / 2 * k1[1], s)
    k3 = f(x + DT / 2 * k2[0], y + DT / 2 * k2[1], s)
    k4 = f(x + DT * k3[0], y + DT * k3[1], s)
    return (x + DT / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
            y + DT / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))


def orbit(x, y, s, t_end, r_stop):
    pts = [(0.0, x, y)]
    t = 0.0
    while t < t_end - 1e-9 and hypot(x, y) < r_stop:
        x, y = rk4(x, y, s)
        t += DT
        pts.append((t, x, y))
    return pts


stable = orbit(1.0, 0.0, -1, 30.0, 9.0)
unstable = orbit(0.2, 0.0, +1, 30.0, 0.9)

CX, CY, S = 160, 145, 110


def P(x, y):
    return round(CX + S * x), round(CY - S * y)


def poly(points, col, sw, dash=""):
    st = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{a},{b}" for a, b in points)
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}"{st}/>'


def thin(seq):
    """Drop consecutive duplicate pixels to keep the file small."""
    out = []
    for p in seq:
        if not out or abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) >= 4:
            out.append(p)
    return out


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M{CX - 125} {CY}H{CX + 125}M{CX} {CY + 125}V{CY - 125}" stroke="{INK}" fill="none"/>')
out.append(poly(thin([P(cos(2 * pi * i / 90), sin(2 * pi * i / 90)) for i in range(91)]), INK, 1.5, "2 3"))
out.append(poly(thin([P(x, y) for _, x, y in stable]), RED, 1.5))
out.append(poly(thin([P(x, y) for _, x, y in unstable]), BLUE, 1.5, "5 3"))
a, b = P(1, 0)
out.append(f'<circle cx="{a}" cy="{b}" r="4" fill="{RED}"/>')
a, b = P(0.2, 0)
out.append(f'<rect x="{a - 4}" y="{b - 4}" width="8" height="8" fill="{BLUE}"/>')
out.append(f'<text x="{CX + 128}" y="{CY + 4}">x</text><text x="{CX + 6}" y="{CY - 128}">y</text>')

# right panel: r(t)
X0, X1, Y0, Y1, TM = 390, 640, 250, 30, 30.0


def Q(t, r):
    return round(X0 + (X1 - X0) * t / TM), round(Y0 - (Y0 - Y1) * r)


out.append(f'<path d="M{X0} {Y1 - 5}V{Y0}H{X1}" stroke="{INK}" fill="none"/>')
ticks = "".join(f"M{Q(t, 0)[0]} {Y0}v4" for t in range(0, 31, 10))
ticks += "".join(f"M{X0} {Q(0, r / 4)[1]}h-4" for r in range(5))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
out.append(poly(thin([Q(t, hypot(x, y)) for t, x, y in stable]), RED, 2))
out.append(poly(thin([Q(t, hypot(x, y)) for t, x, y in unstable]), BLUE, 2, "5 3"))
for t in range(0, 31, 3):
    q = Q(t, (1 + 1.5 * t) ** -0.5)
    out.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="3.5" fill="none" stroke="{OCHRE}" stroke-width="1.5"/>')
t = 0.0
while 25 - 1.5 * t > 0 and (25 - 1.5 * t) ** -0.5 < 0.9:
    q = Q(t, (25 - 1.5 * t) ** -0.5)
    out.append(f'<rect x="{q[0] - 3}" y="{q[1] - 3}" width="6" height="6" fill="none" stroke="{OCHRE}" stroke-width="1.5"/>')
    t += 2.0
for t in range(0, 31, 10):
    out.append(f'<text x="{Q(t, 0)[0]}" y="{Y0 + 17}" text-anchor="middle">{t}</text>')
for r in range(5):
    out.append(f'<text x="{X0 - 8}" y="{Q(0, r / 4)[1] + 4}" text-anchor="end">{r / 4:g}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}" text-anchor="middle">time t</text>')
out.append(f'<text transform="translate(348 {(Y0 + Y1) // 2}) rotate(-90)" text-anchor="middle">distance r from the origin</text>')
out.append(f'<text x="528" y="80" fill="{RED}">stable: −x³, −y³</text>')
out.append(f'<text x="528" y="100" fill="{BLUE}">unstable: +x³, +y³</text>')
out.append(f'<text x="528" y="120" fill="{OCHRE}">○ □ averaged</text>')
out.append(f'<text x="10" y="292">solid: stable; dashed: unstable; dotted: linear centre</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
