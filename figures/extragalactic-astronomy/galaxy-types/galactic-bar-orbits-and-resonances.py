"""Left: closed orbits of the family that supports a bar, integrated in the frame that turns with the bar,
for the potential (V^2/2) ln(Rc^2 + x^2 + y^2/q^2) with V = 220 km/s, Rc = 0.4 kpc, q = 0.85 and pattern
speed 35 km/s/kpc. Right: Omega and Omega -+ kappa/2 for a flat rotation curve of 220 km/s and the radii
where they equal the pattern speed.
Used by extragalactic-astronomy/galaxy-types/galactic-bars-and-secular-evolution."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

V, RC, Q, OB = 220.0, 0.4, 0.85, 35.0


def acc(s):
    x, y, u, w = s
    k = V * V / (RC**2 + x * x + y * y / Q**2)
    return (u, w, -k * x + OB**2 * x + 2 * OB * w, -k * y / Q**2 + OB**2 * y - 2 * OB * u)


def step(s, h):
    def add(a, f):
        return [p + f * q for p, q in zip(s, a)]
    a = acc(s)
    b = acc(add(a, h / 2))
    c = acc(add(b, h / 2))
    e = acc(add(c, h))
    return [p + h / 6 * (i + 2 * j + 2 * k + m) for p, i, j, k, m in zip(s, a, b, c, e)]


def quarter(y0, u0, h=4e-5):
    """From (0, y0) with velocity (-u0, 0) to the long axis: radial velocity there, and the path."""
    s, path = [0.0, y0, -u0, 0.0], [(0.0, y0)]
    while True:
        n = step(s, h)
        if n[1] <= 0:
            f = s[1] / (s[1] - n[1])
            return s[2] + f * (n[2] - s[2]), path + [(s[0] + f * (n[0] - s[0]), 0.0)]
        s = n
        path.append((s[0], s[1]))


def closed(y0, lo, hi):
    """Bisect on the starting speed until the orbit meets the long axis at a right angle."""
    glo = quarter(y0, lo)[0]
    for _ in range(25):
        mid = (lo + hi) / 2
        g = quarter(y0, mid)[0]
        lo, hi, glo = (mid, hi, g) if g * glo > 0 else (lo, mid, glo)
    return quarter(y0, lo)[1]


d = Diagram(760, 420)
CX, CY, S = 185, 215, 26
rcr = V / OB
d.text(CX, 22, "Orbits seen turning with the bar", size=16, bold=True)
d.shapes.append(f'<circle cx="{CX}" cy="{CY}" r="{rcr * S:.1f}" fill="none" stroke="{OCHRE}" stroke-width="2" stroke-dasharray="7 4"/>')
for y0, u in ((0.2, 329), (0.6, 326.3), (0.8, 302.5), (1.2, 256.6), (1.6, 217.8), (2.0, 185.7), (2.5, 151.0), (3.0, 114.7)):
    p = closed(y0, u - 4, u + 4)
    p = p[::max(1, len(p) // 34)] + [p[-1]]
    ring = p + [(x, -y) for x, y in p[::-1]] + [(-x, -y) for x, y in p] + [(-x, y) for x, y in p[::-1]]
    pts = " ".join(f"{CX + S * x:.1f},{CY - S * y:.1f}" for x, y in ring)
    d.shapes.append(f'<polygon points="{pts}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
d.text(CX, CY - rcr * S + 16, "corotation", size=13)
d.line([(CX - 26 * 2.5, 398), (CX + 26 * 2.5, 398)], lw=2)
d.text(CX + 26 * 2.5 + 8, 398, "5 kpc", size=13, anchor="start")

X0, Y0, W, H = 430, 50, 300, 310
RM, OM = 13.0, 100.0


def px(r):
    return X0 + W * r / RM


def py(o):
    return Y0 + H * (1 - o / OM)


d.text(X0 + W / 2, 22, "Where the resonances lie", size=16, bold=True)
d.line([(X0, Y0), (X0, Y0 + H), (X0 + W, Y0 + H)])
for r in (0, 4, 8, 12):
    d.text(px(r), Y0 + H + 16, r, size=13)
for o in (0, 50, 100):
    d.text(X0 - 8, py(o), o, size=13, anchor="end")
d.text(X0 + W / 2, Y0 + H + 40, "radius (kpc)")
d.text(X0 - 30, Y0 - 13, "km/s per kpc", size=12, anchor="start")
F = math.sqrt(2) / 2
for f, col, dash, lab, at in ((1 - F, BLUE, "3 3", "Ω − κ/2", (3.5, 23)), (1, INK, None, "Ω", (3.6, 72)), (1 + F, RED, "8 4", "Ω + κ/2", (6.8, 74))):
    r0 = max(f * V / OM, 0.3)
    pts = [(px(r), py(f * V / r)) for r in [r0 * (RM / r0)**(k / 40) for k in range(41)]]
    d.line(pts, color=col, lw=2, dash=dash)
    d.text(px(at[0]), py(at[1]), lab, color=col, anchor="start")
    r = f * V / OB
    d.line([(px(r), py(OB)), (px(r), Y0 + H)], color=GREY, lw=1)
    d.node(px(r), py(OB), r=4.5, fill=OCHRE)
d.line([(X0, py(OB)), (X0 + W, py(OB))], color=OCHRE, lw=2)
d.text(px(7.9), py(OB) - 11, "bar, 35", color=INK, size=13)
for r, t, o in ((1.84, "inner", 4), (6.29, "corotation", 4), (10.73, "outer", 12)):
    d.text(px(r) + 4, py(o), t, size=12, anchor="start")
d.save(__file__)
