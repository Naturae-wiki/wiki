"""Left: energy of two water molecules 275 pm apart (O to O) against the angle between the donor O-H bond and
the O...O line, in the SPC/E model (point charges plus a Lennard-Jones term). Right: the adenine-thymine base
pair with its two hydrogen bonds. Used by content/general-chemistry/chemical-bonding/hydrogen-bonding.md"""
import sys
from math import cos, dist, pi, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

KE, Q, D, HOH = 1389.35, 0.4238, 1.0, radians(109.47)  # kJ/mol*A/e^2, e, A (SPC/E)
SIG, EPS, R = 3.166, 0.650, 2.75


def energy(b):
    """b: angle of the donor O-H bond from the O...O line; the other hydrogen turns away from the acceptor."""
    donor = [(-2 * Q, (0, 0, 0)), (Q, (cos(b), sin(b), 0)), (Q, (cos(b + HOH), sin(b + HOH), 0))]
    t, c, s = radians(55), cos(HOH / 2), sin(HOH / 2)  # the acceptor's hydrogens point away from the donor
    acceptor = [(-2 * Q, (R, 0, 0))] + [(Q, (R + cos(t) * c, -sin(t) * c, z * s)) for z in (1, -1)]
    coul = sum(KE * p * q / dist(a, d) for p, a in donor for q, d in acceptor)
    return coul + 4 * EPS * ((SIG / R) ** 12 - (SIG / R) ** 6)


fig = Svg(660, 330, font=13)
X = lambda a: 62 + a / 90 * 215
Y = lambda e: 160 - e * 3.6
fig.text(170, 20, "Tilting the donor O–H bond", weight="bold")
fig.line(62, 45, 62, 280)
fig.line(62, 280, 277, 280)
fig.line(62, Y(0), 277, Y(0), width=0.8, dash="2 3")
for a in range(0, 91, 30):
    fig.line(X(a), 280, X(a), 285)
    fig.text(X(a), 300, str(a))
for e in range(-30, 31, 10):
    fig.line(57, Y(e), 62, Y(e))
    fig.text(52, Y(e) + 4.5, str(e).replace("-", "−"), anchor="end")
fig.text(170, 320, "angle H–O···O / degrees")
fig.raw('<text x="18" y="162" font-size="13" text-anchor="middle" fill="#2b2724" transform="rotate(-90 18 162)">energy / (kJ/mol)</text>')
fig.path([(X(a), Y(energy(radians(a)))) for a in range(0, 91, 2)], BLUE, 2.2)
fig.text(140, 262, "straight: attraction", color=BLUE, anchor="start")
fig.text(170, 74, "bent: repulsion", color=BLUE)

# adenine (right) and thymine (left); hexagon vertices on the unit circle
hexa = lambda x, deg, r=1: (x + r * cos(radians(deg)), r * sin(radians(deg)))
G = 4.15
C5, C4 = hexa(G, 60), hexa(G, 0)
m = ((C5[0] + C4[0]) / 2, (C5[1] + C4[1]) / 2)
u = (cos(radians(30)), sin(radians(30)))
v = (-u[1], u[0])  # along C4 -> C5
w = lambda a, b: (m[0] + a * u[0] + b * v[0], m[1] + a * u[1] + b * v[1])
N7, N9, C8 = w(sin(radians(72)), 0.809), w(sin(radians(72)), -0.809), w(1.539, 0)
R9 = (N9[0] + 0.55, N9[1] - 0.8)
ATOMS = [("N", *hexa(0, 0)), ("", *hexa(0, 60)), ("", *hexa(0, 120)), ("", *hexa(0, 180)), ("N", *hexa(0, 240)),
         ("", *hexa(0, 300)), ("O", *hexa(0, 60, 2)), ("O", *hexa(0, 300, 2)), ("<H_3C", *hexa(0, 120, 2)),
         ("R", *hexa(0, 240, 2)), ("H", 1.78, 0),
         ("N", *hexa(G, 180)), ("", *hexa(G, 120)), ("", *C5), ("", *C4), ("N", *hexa(G, 300)), ("", *hexa(G, 240)),
         ("N", *hexa(G, 120, 2)), ("H", G - 1.78, 3 ** 0.5), ("H", G - 0.6, 3 ** 0.5 + 0.68),
         ("N", *N7), ("", *C8), ("N", *N9), ("R", *R9)]
BONDS = [(0, 1, 1), (1, 2, 1), (2, 3, 2), (3, 4, 1), (4, 5, 1), (5, 0, 1), (1, 6, 2), (5, 7, 2), (2, 8, 1), (4, 9, 1),
         (0, 10, 1), (11, 12, 2), (12, 13, 1), (13, 14, 2), (14, 15, 1), (15, 16, 2), (16, 11, 1), (12, 17, 1),
         (17, 18, 1), (17, 19, 1), (13, 20, 1), (20, 21, 2), (21, 22, 1), (22, 14, 1), (22, 23, 1)]
fig.text(478, 20, "Adenine–thymine base pair", weight="bold")
pos = fig.molecule(ATOMS, BONDS, x=478, y=160, scale=40, size=14)
for d, a in ((18, 6), (10, 11)):
    (x1, y1), (x2, y2) = pos[d], pos[a]
    s = 1 if x2 > x1 else -1
    fig.line(x1 + 9 * s, y1, x2 - 9 * s, y2, RED, 2.2, dash="2 5")
fig.text(385, 285, "thymine")
fig.text(560, 285, "adenine")
fig.text(478, 320, "dotted: hydrogen bonds; R: the sugar")
fig.save(__file__)
if __name__ == "__main__":
    print([round(energy(radians(a)), 1) for a in range(0, 91, 10)], file=sys.stderr)
