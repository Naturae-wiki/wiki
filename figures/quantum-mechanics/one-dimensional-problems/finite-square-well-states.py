"""Bound states of an electron in a finite square well of width 1 nm and depth 1 eV.

Left: graphical solution. With z = kL/2 and z0 = sqrt(2 m V0) L / (2 hbar), bound states are the
crossings of the circle arc sqrt(z0^2 - z^2) with z tan z (even states) and -z cot z (odd states).
Right: the well, its two levels and the wave functions, which leak into the walls.
Used by content/quantum-mechanics/one-dimensional-problems/finite-square-well.md.

Run: python figures/quantum-mechanics/one-dimensional-problems/finite-square-well-states.py
"""

from math import cos, exp, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
C = 0.0380998                # hbar^2 / (2 m_e) in eV nm^2
V0, L = 1.0, 1.0             # eV, nm
Z0 = sqrt(V0 / C) * L / 2
Y0, Y1 = 275, 30


def poly(points, style):
    """Polyline through pixel points."""
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" {style}/>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


def boxed(x, y, w, s, extra=""):
    """Centred text on a white background, for labels that cross lines."""
    return (f'<rect x="{x - w / 2:.1f}" y="{y - 11:.1f}" width="{w}" height="15" fill="#fff"/>'
            + text(x, y, s, f'text-anchor="middle" {extra}'))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       'stroke-linejoin="round">']


def solve(odd):
    """Lowest root of the matching condition of the given parity, by bisection."""
    lo, hi = (pi / 2, Z0) if odd else (0.0, pi / 2)
    f = (lambda z: -z * cos(z) / sin(z)) if odd else (lambda z: z * sin(z) / cos(z))
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(mid) < sqrt(Z0 * Z0 - mid * mid):
            lo = mid
        else:
            hi = mid
    return lo


def px(z):
    return 50 + z / 3.3 * 250


def py(u):
    return Y0 - u / 3.3 * (Y0 - Y1)


ROOTS = [solve(False), solve(True)]

# --- Left: graphical solution ---
out.append(f'<path d="M50 {Y1}V{Y0}H300" fill="none" stroke="{INK}"/>')
for z, lab in ((pi / 2, "π/2"), (pi, "π")):
    out.append(f'<path d="M{px(z):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-width="0.7" stroke-dasharray="1 3"/>')
    out.append(text(px(z), Y0 + 17, lab, 'text-anchor="middle"'))
out.append(text(50, Y0 + 17, "0", 'text-anchor="middle"'))
arc = [(px(Z0 * sin(i * pi / 80)), py(Z0 * cos(i * pi / 80))) for i in range(41)]
out.append(poly(arc, f'stroke="{INK}" stroke-width="2"'))
even = [(z, z * sin(z) / cos(z)) for z in (i * 0.03 for i in range(48))]
odd = [(z, -z * cos(z) / sin(z)) for z in (pi / 2 + i * 0.02 for i in range(60))]
out.append(poly([(px(z), py(u)) for z, u in even if u < 3.2], f'stroke="{RED}" stroke-width="2"'))
out.append(poly([(px(z), py(u)) for z, u in odd if u < 3.2], f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 3"'))
for z, color in zip(ROOTS, (RED, BLUE)):
    out.append(f'<circle cx="{px(z):.1f}" cy="{py(sqrt(Z0 * Z0 - z * z)):.1f}" r="5" fill="{color}"/>')
out.append(boxed(px(0.72), py(1.5), 48, 'z tan z', f'fill="{RED}"'))
out.append(boxed(px(2.87), py(2.55), 62, '−z cot z', f'fill="{BLUE}"'))
out.append(text(px(0.08), py(2.75), '√(z₀² − z²)'))
out.append(text(px(Z0), Y0 + 17, 'z₀', 'text-anchor="middle"'))
out.append(text(175, Y0 + 38, 'z = kL/2', 'text-anchor="middle"'))
out.append(f'<text transform="translate(34 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">κL/2</text>')
out.append(text(175, 16, "matching condition", 'text-anchor="middle"'))


# --- Right: well, levels, wave functions ---
def wx(x):
    return 480 + x * 95


def ey(e):
    return Y0 - e / 1.25 * (Y0 - Y1)


for xa, xb in ((-1.2, -0.5), (0.5, 1.2)):
    out.append(f'<rect x="{wx(xa):.1f}" y="{ey(V0):.1f}" width="{wx(xb) - wx(xa):.1f}" height="{Y0 - ey(V0):.1f}" '
               f'fill="{INK}" opacity="0.12"/>')
out.append(f'<path d="M{wx(-1.2):.1f} {ey(V0):.1f}H{wx(-0.5):.1f}V{Y0}H{wx(0.5):.1f}V{ey(V0):.1f}H{wx(1.2):.1f}" '
           f'fill="none" stroke="{INK}" stroke-width="2"/>')
for i, (z, color, dash) in enumerate(zip(ROOTS, (RED, BLUE), ("", ' stroke-dasharray="7 3"'))):
    k, kap = 2 * z / L, 2 * sqrt(Z0 * Z0 - z * z) / L
    e = C * k * k
    y = ey(e)
    out.append(f'<path d="M{wx(-1.2):.1f} {y:.1f}H{wx(1.2):.1f}" stroke="{INK}" stroke-width="0.7"/>')

    def psi(x):
        inside, edge = (sin(k * x), sin(z)) if i else (cos(k * x), cos(z))
        sign = -1 if i and x < 0 else 1
        return inside if abs(x) < L / 2 else sign * edge * exp(-kap * (abs(x) - L / 2))

    out.append(poly([(wx(j / 50), y - 34 * psi(j / 50)) for j in range(-60, 61)], f'stroke="{color}" stroke-width="2"{dash}'))
    out.append(text(wx(1.2) + 5, y + 4, f'{e:.2f} eV'))
out.append(text(wx(1.2) + 5, ey(V0) + 4, 'V₀ = 1 eV'))
for x, lab in ((-0.5, "−0.5"), (0, "0"), (0.5, "0.5")):
    out.append(text(wx(x), Y0 + 17, lab, 'text-anchor="middle"'))
out.append(text(wx(0), Y0 + 38, 'position x (nm)', 'text-anchor="middle"'))
out.append(text(wx(0), 16, "wave functions on their levels", 'text-anchor="middle"'))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
