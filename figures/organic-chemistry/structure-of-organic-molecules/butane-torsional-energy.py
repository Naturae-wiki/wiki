"""Energy of butane against the C-C-C-C dihedral angle, with Newman projections along C2-C3.
The curve is E = a0 + a1 cos(phi) + a2 cos(2 phi) + a3 cos(3 phi), fixed by four values in kJ/mol:
0 at 180 degrees (anti), 3.8 at the gauche minimum, 16 at 120 degrees, 19 at 0 degrees.
Used by organic-chemistry/structure-of-organic-molecules/conformations-of-alkanes."""
import sys
from math import cos, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

EC, HH, G = 19.0, 16.0, 3.8


def coefficients(e60):
    """Solve the four linear conditions E(180) = 0, E(120) = 16, E(0) = 19, E(60) = e60."""
    a13 = EC / 2                       # a1 + a3, from E(0) - E(180)
    a02 = EC / 2                       # a0 + a2
    # E(60) = a0 + a1/2 - a2/2 - a3 ; E(120) = a0 - a1/2 - a2/2 + a3
    s, d = (e60 + HH) / 2, e60 - HH    # s = a0 - a2/2 ; d = a1 - 2 a3
    a2 = (a02 - s) / 1.5
    a3 = (a13 - d) / 3
    return a02 - a2, a13 - a3, a2, a3


def energy(phi, a):
    return sum(c * cos(n * radians(phi)) for n, c in enumerate(a))


lo, hi = 3.0, 5.0                      # shift E(60) until the minimum itself is 3.8
for _ in range(50):
    mid = (lo + hi) / 2
    low = min(energy(40 + 0.1 * k, coefficients(mid)) for k in range(500))
    lo, hi = (mid, hi) if low < G else (lo, mid)
A = coefficients(lo)
print("coefficients", [round(c, 3) for c in A])

fig = Svg(660, 440)
X0, X1, Y0, Y1 = 70, 630, 390, 176     # plot frame; energy 0 to 20


def X(phi):
    return X0 + (X1 - X0) * phi / 360


def Y(e):
    return Y0 - (Y0 - Y1) * e / 20


fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1 - 4)
for e in (0, 5, 10, 15, 20):
    fig.line(X0 - 5, Y(e), X0, Y(e), width=1.2)
    fig.text(X0 - 9, Y(e) + 5, str(e), 13, anchor="end")
for phi in range(0, 361, 60):
    fig.line(X(phi), Y0, X(phi), Y0 + 5, width=1.2)
    fig.text(X(phi), Y0 + 20, f"{phi}°", 13)
fig.text(350, 432, "dihedral angle C–C–C–C", 14)
fig.raw('<text transform="translate(26,283) rotate(-90)" font-size="14" fill="#2b2724" text-anchor="middle">energy (kJ/mol)</text>')
fig.path([(X(5 * k), Y(energy(5 * k, A))) for k in range(73)], BLUE, 2.6)
fig.text(X(180), Y(0) - 52, "anti: 0", 13, GREEN)
for phi in (61, 299):
    fig.text(X(phi), Y(3.8) + 20, "gauche: 3.8", 13, GREEN)
for phi in (120, 240):
    fig.text(X(phi), Y(16) - 8, "16", 14, RED)
fig.text(X(0) + 10, Y(19) - 6, "19", 14, RED, "start")
fig.text(X(360) - 10, Y(19) - 6, "19", 14, RED, "end")


def newman(x, y, phi):
    """Front carbon: centre point; back carbon: circle. Filled disc: front CH3, open disc: back CH3."""
    r, b = 17, 31
    shift = 13 if phi % 120 == 0 else 0      # eclipsed bonds are drawn slightly apart
    for k in range(3):
        t = radians(phi + 120 * k + shift)
        fig.line(x + r * sin(t), y - r * cos(t), x + b * sin(t), y - b * cos(t), width=1.8)
    fig.circle(x, y, r, fill="#fbf8f2", width=1.6)
    for k in range(3):
        t = radians(120 * k)
        fig.line(x, y, x + b * sin(t), y - b * cos(t), width=1.8)
    t = radians(phi + shift)
    fig.circle(x + (b + 2) * sin(t), y - (b + 2) * cos(t), 6, fill="#fbf8f2", stroke=RED, width=2)
    fig.circle(x, y - b - 2, 6, fill=RED, stroke=RED)


for phi in range(0, 361, 60):
    newman(X(phi) + (-14 if phi == 360 else 14 if phi == 0 else 0), 92, phi)
    fig.text(X(phi) + (-14 if phi == 360 else 14 if phi == 0 else 0), 148,
             {0: "eclipsed", 60: "gauche", 120: "eclipsed", 180: "anti"}[min(phi, 360 - phi)], 13, italic=True)
fig.circle(150, 20, 6, fill=RED, stroke=RED)
fig.text(162, 25, "front CH_3", 13, anchor="start")
fig.circle(262, 20, 6, fill="#fbf8f2", stroke=RED, width=2)
fig.text(274, 25, "rear CH_3", 13, anchor="start")
fig.text(372, 25, "plain bond ends: H", 13, anchor="start")
fig.save(__file__)
