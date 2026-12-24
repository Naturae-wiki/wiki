"""Vertices of Yang-Mills theory and the rotation produced by constant, non-commuting potentials.

Left: the three interaction vertices, with their power of the coupling g. Right: a doublet of
SU(2) is carried around a square of side s in the xy plane, with the constant potentials
A_x = a T^1 and A_y = a T^2. The product of the four matrices exp(-+ i g a s T) is a rotation in
colour space by an angle theta with cos(theta/2) = 1 - 2 sin^4(g a s / 2). It is drawn against
(g a s)^2, with the small-square law theta = (g a s)^2 and the result, zero, when both potentials
point along the same generator.
Used by content/quantum-field-theory/non-abelian-gauge-theories/yang-mills-theory.md.

Writes a small hand-built SVG next to this script; needs numpy for the check of the formula.
Run: python figures/quantum-field-theory/non-abelian-gauge-theories/yang-mills-vertices-and-loop.py
"""
from math import acos, cos, hypot, pi, sin, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 300
RX0, RX1, RY0, RY1 = 425, 660, 245, 35     # right panel
X_MAX, Y_MAX = 2.0, 2.0


def angle(x):
    """Rotation angle for x = (g a s)^2."""
    return 2 * acos(1 - 2 * sin(sqrt(x) / 2) ** 4)


def u(sigma, al):
    """exp(-i al sigma / 2)."""
    return cos(al / 2) * np.eye(2) - 1j * sin(al / 2) * sigma


S1, S2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]])
for al in (0.1, 0.5, 1.0, 1.4):
    loop = u(S2, -al) @ u(S1, -al) @ u(S2, al) @ u(S1, al)
    assert abs(2 * acos(np.trace(loop).real / 2) - angle(al * al)) < 1e-6


def gluon(x0, y0, x1, y1):
    """Curly line."""
    length = hypot(x1 - x0, y1 - y0)
    ex, ey = (x1 - x0) / length, (y1 - y0) / length
    loops = max(3, round(length / 8.5))
    r, n, pts = 4.6, loops * 9, []
    for i in range(n + 1):
        ph = 2 * pi * loops * i / n
        a = (length - 0) * i / n + r * sin(ph)
        b = r * (1 - cos(ph)) - r
        b += r * (1 - min(1, 6 * min(i, n - i) / n))
        pts.append(f"{x0 + a * ex - b * ey:.0f},{y0 + a * ey + b * ex:.0f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="1.6"/>'


def it(s):
    """Symbols stay upright: some renderers misplace tspans in centred text."""
    return s


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
Y = 130
for xc, name, power in ((62, "matter and", "g"), (180, "three gauge", "g"), (300, "four gauge", "g²")):
    if name == "matter and":
        o.append(gluon(xc, Y - 62, xc, Y))
        o.append(f'<path d="M{xc - 42} {Y + 48}L{xc} {Y}L{xc + 42} {Y + 48}" fill="none" stroke="{INK}" stroke-width="2"/>')
        for ax, ay, dx, dy in ((-18, 20.6, .659, -.753), (24, 27.4, .659, .753)):   # tip and direction
            bx, by = xc + ax - 10 * dx, Y + ay - 10 * dy
            o.append(f'<path d="M{xc + ax:.1f} {Y + ay:.1f}L{bx - 4 * dy:.1f} {by + 4 * dx:.1f}L{bx + 4 * dy:.1f} {by - 4 * dx:.1f}z" fill="{INK}"/>')
    elif name == "three gauge":
        o += [gluon(xc, Y - 62, xc, Y), gluon(xc - 42, Y + 48, xc, Y), gluon(xc + 42, Y + 48, xc, Y)]
    else:
        o += [gluon(xc + a * 42, Y + b * 48, xc, Y) for a in (-1, 1) for b in (-1, 1)]
    o.append(f'<circle cx="{xc}" cy="{Y}" r="4" fill="{RED}"/>')
    o.append(f'<text x="{xc}" y="208" text-anchor="middle">{name}</text>')
    o.append(f'<text x="{xc}" y="223" text-anchor="middle">{"gauge field" if name[0] == "m" else "fields"}</text>')
    o.append(f'<text x="{xc}" y="246" text-anchor="middle" fill="{RED}">strength {it(power)}</text>')
o.append(f'<path d="M121 45V250" stroke="{INK}" stroke-dasharray="2 4"/>')
o.append('<text x="240" y="30" text-anchor="middle">only in a non-abelian theory</text>')


def px(x):
    return RX0 + x / X_MAX * (RX1 - RX0)


def py(y):
    return RY0 - y / Y_MAX * (RY0 - RY1)


o.append(f'<g fill="none" stroke="{INK}"><path d="M{RX0} {RY1 - 8}V{RY0}H{RX1}' +
         "".join(f"M{px(v):.1f} {RY0}v4M{RX0} {py(v):.1f}h-4" for v in (0, .5, 1, 1.5, 2)) + '"/></g>')
o.append(f'<path d="M{RX0} {RY0}L{px(2):.1f} {py(2):.1f}" stroke="{INK}" stroke-dasharray="6 4"/>')
o.append('<polyline points="' + " ".join(f"{px(i / 20):.1f},{py(angle(i / 20)):.1f}" for i in range(41)) +
         f'" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
o.append(f'<path d="M{RX0} {RY0}H{RX1}" stroke="{GREEN}" stroke-width="3" stroke-dasharray="2 4"/>')
for v in (0, .5, 1, 1.5, 2):
    o.append(f'<text x="{px(v):.1f}" y="{RY0 + 18}" text-anchor="middle">{v:g}</text>')
    o.append(f'<text x="{RX0 - 8}" y="{py(v) + 4:.1f}" text-anchor="end">{v:g}</text>')
o.append(f'<text x="{(RX0 + RX1) / 2}" y="285" text-anchor="middle">({it("gas")})², proportional to the area</text>')
o.append(f'<text transform="translate(384 {(RY0 + RY1) / 2}) rotate(-90)" text-anchor="middle">rotation angle {it("θ")} (rad)</text>')
o.append(f'<text x="{px(1.12):.0f}" y="{py(1.42):.0f}" text-anchor="end">small-square law</text>')
o.append(f'<text x="{px(1.42):.0f}" y="{py(.95):.0f}" fill="{BLUE}">exact</text>')
o.append(f'<text x="{px(1):.0f}" y="{RY0 - 9}" fill="{GREEN}" text-anchor="middle">same generator: no rotation</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
