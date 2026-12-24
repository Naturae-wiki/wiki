"""Shrinking a contour onto the singularities: f(z) = e^z / (z^2 (z - 1)).

The circle |z| = 2 encloses the double pole at 0 and the simple pole at 1. It can be deformed
into two small circles joined to it by corridors whose two sides cancel. A second contour,
|z| = 1/2, encloses only the double pole. The script computes both contour integrals by the
trapezoid rule and compares them with 2 pi i times the enclosed residues (-2 at 0, e at 1).
Used by content/analysis/complex-analysis/residue-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/residue-theorem-contour-deformation.py
"""
import cmath
from math import e, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 320
CX, CY, S = 165, 160, 70          # pixel centre of z = 0 and pixels per unit
EPS, GAP = 0.22, 0.05             # small-circle radius and corridor half-width (units of z)


def f(z):
    return cmath.exp(z) / (z * z * (z - 1))


def contour_integral(c, r, m=2000):
    tot = 0
    for k in range(m):
        w = r * cmath.exp(2j * pi * k / m)
        tot += f(c + w) * 1j * w
    return tot * 2 * pi / m


I2, Ihalf = contour_integral(0, 2), contour_integral(0, 0.5)
RES = {0: -2.0, 1: e}


def P(z):
    return f"{CX + z.real * S:.0f} {CY - z.imag * S:.0f}"


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def keyhole_path():
    """Big circle with two corridors down to the small circles at 0 and 1, along the lower side.

    Corridors leave the big circle at angles -100 and -60 degrees (pointing roughly down) and run
    straight to the small circles. Built as one closed path in the anticlockwise sense.
    """
    d, pts = [], []
    for (c, ang) in ((0, -100), (1, -60)):
        a = ang * pi / 180
        u = cmath.exp(1j * a)                      # corridor direction from c outwards
        n = 1j * u                                  # normal
        pts.append((c, u, n))
    (c1, u1, n1), (c2, u2, n2) = pts
    # points where corridor sides meet the big circle (solve |c + t u + s n| = 2)
    def hit(c, u, n, s):
        # find t>0 with |c + s n + t u| = 2
        b = c + s * n
        bu = (b * u.conjugate()).real
        t = -bu + (bu * bu - (abs(b) ** 2 - 4)) ** 0.5
        return b + t * u
    def small(c, u, n, s):
        t = (EPS * EPS - GAP * GAP) ** 0.5
        return c + s * n + t * u
    A2, B2 = hit(c2, u2, n2, GAP), hit(c2, u2, n2, -GAP)   # corridor 2 sides on big circle
    A1, B1 = hit(c1, u1, n1, GAP), hit(c1, u1, n1, -GAP)
    s2a, s2b = small(c2, u2, n2, GAP), small(c2, u2, n2, -GAP)
    s1a, s1b = small(c1, u1, n1, GAP), small(c1, u1, n1, -GAP)
    R = 2 * S
    r = EPS * S
    # anticlockwise along big circle from A2 to B1 (long way), corridor 1 in, clockwise round small 1,
    # out, short arc B1->A1? Order: go A2 -> (big arc ccw) -> B1, in along -GAP side to s1b,
    # around small circle clockwise to s1a, out to A1, short big arc A1 -> B2, in to s2b,
    # around small circle 2 clockwise to s2a, out to A2.
    d.append(f"M{P(A2)}")
    d.append(f"A{R} {R} 0 1 0 {P(B1)}")
    d.append(f"L{P(s1b)}")
    d.append(f"A{r:.0f} {r:.0f} 0 1 1 {P(s1a)}")
    d.append(f"L{P(A1)}")
    d.append(f"A{R} {R} 0 0 0 {P(B2)}")
    d.append(f"L{P(s2b)}")
    d.append(f"A{r:.0f} {r:.0f} 0 1 1 {P(s2a)}")
    d.append("Z")
    return "".join(d)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M{CX - 160} {CY}H{CX + 165}M{CX} {CY - 152}V{CY + 152}" stroke="{INK}" stroke-width="0.7"/>')
out.append(f'<path d="{keyhole_path()}" fill="{BLUE}" fill-opacity="0.08" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S // 2}" fill="none" stroke="{OCHRE}" stroke-width="2" stroke-dasharray="6 4"/>')
# Direction arrows: anticlockwise on the big circle (top), at angle 90 deg.
ax, ay = CX, CY - 2 * S
out.append(f'<path d="M{ax + 6} {ay - 6}L{ax - 4} {ay}L{ax + 6} {ay + 6}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
ax, ay = CX, CY - S // 2
out.append(f'<path d="M{ax + 5} {ay - 5}L{ax - 3} {ay}L{ax + 5} {ay + 5}" fill="none" stroke="{OCHRE}" stroke-width="2"/>')
# Poles: filled square for the double pole, cross for the simple pole.
out.append(f'<rect x="{CX - 5}" y="{CY - 5}" width="10" height="10" fill="{RED}"/>')
x1 = CX + S
out.append(f'<path d="M{x1 - 6} {CY - 6}l12 12M{x1 - 6} {CY + 6}l12 -12" stroke="{RED}" stroke-width="2.5"/>')
out.append(f'<text x="{CX - 22}" y="{CY - 8}" fill="{RED}">0</text>')
out.append(f'<text x="{x1 + 14}" y="{CY - 16}" fill="{RED}">1</text>')
out.append(f'<text x="{CX + 2 * S + 4}" y="{CY + 16}">2</text>')
out.append(f'<text x="{CX + 112}" y="{CY - 120}" fill="{BLUE}">|{it("z")}| = 2</text>')

x0 = 350
lines = [
    (f'{it("f")}({it("z")}) = exp({it("z")}) / ({it("z")}²({it("z")} − 1))', INK, "bold"),
    ("", INK, ""),
    (f"■ double pole at 0, residue {RES[0]:g}".replace("-", "−"), RED, ""),
    (f"× simple pole at 1, residue e = {RES[1]:.3f}", RED, ""),
    ("", INK, ""),
    (f"— |{it('z')}| = 2, shrunk onto both poles:", BLUE, ""),
    (f"   ∮ = {I2.imag:.3f} {it('i')} = 2π{it('i')}(e − 2)", BLUE, ""),
    (f"- - |{it('z')}| = 1/2, double pole only:", OCHRE, ""),
    (f"   ∮ = {Ihalf.imag:.3f} {it('i')} = 2π{it('i')}·(−2)".replace("-1", "−1"), OCHRE, ""),
    ("", INK, ""),
    ("the two sides of each corridor cancel", INK, ""),
]
y = 40
for text, col, weight in lines:
    if text:
        fw = f' font-weight="{weight}"' if weight else ""
        out.append(f'<text x="{x0}" y="{y}" fill="{col}"{fw}>{text}</text>')
    y += 22
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(I2, 2j * pi * (e - 2), Ihalf, -4j * pi)
