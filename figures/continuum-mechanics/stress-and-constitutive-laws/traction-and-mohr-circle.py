"""Plane stress sigma11 = 70, sigma22 = 10, sigma12 = 40 (MPa), the second example of the page.

Left: tractions t = sigma n on the four faces of a small square element, drawn to scale. Right:
Mohr's circle of the state, computed from t = sigma n for all directions of the normal, with the
principal stresses, the greatest shear and the plane with its normal at 60 degrees.
Used by content/continuum-mechanics/stress-and-constitutive-laws/stress-tensor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/traction-and-mohr-circle.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
S11, S22, S12 = 70.0, 10.0, 40.0
W, H = 680, 330


def traction(n):
    return S11 * n[0] + S12 * n[1], S12 * n[0] + S22 * n[1]


def plane(t):
    """Normal stress and size of the shear on the plane with its normal at the angle t."""
    n = (cos(t), sin(t))
    f = traction(n)
    return f[0] * n[0] + f[1] * n[1], abs(-f[0] * n[1] + f[1] * n[0])


pts = [plane(pi * i / 72) for i in range(73)]
assert all(abs(hypot(s - 40, q) - 50) < 1e-9 for s, q in pts)


def arrow(x, y, dx, dy, color):
    """Arrow from (x, y), components in pixels, y downwards."""
    L = hypot(dx, dy)
    ux, uy = dx / L, dy / L
    a, b = x + dx, y + dy
    return (f'<path d="M{x:.1f} {y:.1f}L{a - 6 * ux:.1f} {b - 6 * uy:.1f}" stroke="{color}" stroke-width="2.4"/>'
            f'<path d="M{a:.1f} {b:.1f}L{a - 11 * ux - 5 * uy:.1f} {b - 11 * uy + 5 * ux:.1f}'
            f'L{a - 11 * ux + 5 * uy:.1f} {b - 11 * uy - 5 * ux:.1f}z" fill="{color}"/>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


CX, CY, A, K = 150, 165, 50, 1.05  # centre, half side of the element, pixels per MPa
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<rect x="{CX - A}" y="{CY - A}" width="{2 * A}" height="{2 * A}" fill="none" stroke="{INK}" '
     f'stroke-width="1.8"/>']
for n, c in (((1, 0), RED), ((-1, 0), RED), ((0, 1), BLUE), ((0, -1), BLUE)):
    t = traction(n)
    o.append(arrow(CX + A * n[0], CY - A * n[1], K * t[0], -K * t[1], c))
o.append(f'<text x="{CX + A + 20}" y="{CY + 20}" fill="{RED}">(70, 40)</text>'
         f'<text x="{CX - A - 78}" y="{CY - 9}" fill="{RED}">(−70, −40)</text>'
         f'<text x="{CX + 50}" y="{CY - A - 18}" fill="{BLUE}">(40, 10)</text>'
         f'<text x="{CX - 128}" y="{CY + A + 28}" fill="{BLUE}">(−40, −10)</text>')
o.append(arrow(24, 312, 34, 0, INK) + arrow(24, 312, 0, -34, INK))
o.append(f'<text x="64" y="317">{it("x")}₁</text><text x="30" y="282">{it("x")}₂</text>')
o.append(f'<text x="20" y="20">tractions on a small element, in MPa</text>')

G = 2.7


def X(s):
    return 390 + G * s


def Y(q):
    return 230 - G * q


o.append(f'<path d="M{X(-20):.0f} {Y(0)}H{X(100):.0f}M{X(-20):.0f} {Y(0)}V{Y(62):.0f}'
         + "".join(f"M{X(s):.0f} {Y(0)}v5" for s in range(-20, 101, 20))
         + "".join(f"M{X(-20):.0f} {Y(q):.0f}h-5" for q in (20, 40, 60)) + f'" stroke="{INK}" fill="none"/>')
o.append('<polyline points="' + " ".join(f"{X(s):.1f},{Y(q):.1f}" for s, q in pts[:73])
         + f'" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
o.append(f'<path d="M{X(40)} {Y(0)}V{Y(50):.0f}" stroke="{INK}" stroke-dasharray="5 3"/>')
for s in (-10, 90):
    o.append(f'<circle cx="{X(s):.1f}" cy="{Y(0)}" r="5" fill="{RED}"/>')
s60, q60 = plane(radians(60))
o.append(f'<rect x="{X(s60) - 5:.1f}" y="{Y(q60) - 5:.1f}" width="10" height="10"/>')
o.append(f'<text x="{X(s60) + 10:.1f}" y="{Y(q60) - 4:.1f}">normal at 60°</text>')
o.append(f'<text x="{X(40) + 6}" y="{Y(24):.0f}">greatest</text><text x="{X(40) + 6}" y="{Y(18):.0f}">shear 50</text>')
o.append(f'<g fill="{RED}"><text x="{X(90) + 4:.0f}" y="{Y(0) - 12}">90</text>'
         f'<text x="{X(-10) + 9:.0f}" y="{Y(0) - 12}">−10</text></g>')
o.append('<g text-anchor="middle">' + "".join(
    f'<text x="{X(s):.0f}" y="{Y(0) + 20}">{str(s).replace("-", "−")}</text>' for s in range(-20, 101, 20)))
o.append(f'<text x="{X(40)}" y="{Y(0) + 44}">normal stress (MPa)</text></g>')
o.append('<g text-anchor="end">' + "".join(
    f'<text x="{X(-20) - 9:.0f}" y="{Y(q) + 5:.0f}">{q}</text>' for q in (20, 40, 60)) + "</g>")
o.append(f'<text x="{X(-20) - 26:.0f}" y="{Y(62) - 12:.0f}">size of the shear stress (MPa)</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
