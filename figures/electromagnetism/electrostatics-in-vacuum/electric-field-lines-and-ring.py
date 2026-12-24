"""Field lines of two unequal charges, and the field on the axis of a charged ring.

Left: lines of E for +2q at x = 0 and -q at x = d, integrated numerically (Runge-Kutta) from 16
equally spaced directions around +2q, with the zero of the field at x = d sqrt(2)/(sqrt(2) - 1).
Right: E(x) on the axis of a ring of radius a, in units of Q/(4 pi eps0 a^2), and the field of
the same charge at the centre. Used by content/electromagnetism/electrostatics-in-vacuum/electric-field.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/electric-field-lines-and-ring.py
"""
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
CHARGES = [(0.0, 0.0, 2.0), (1.0, 0.0, -1.0)]
OX, OY, D = 112, 160, 66                 # pixel of +2q, pixels per d
LEFT, RIGHT, TOP, BOTTOM = 8, 364, 26, 294  # frame of the left panel


def unit_field(x, y):
    """Direction of E at (x, y)."""
    ex = sum(q * (x - a) / hypot(x - a, y - b) ** 3 for a, b, q in CHARGES)
    ey = sum(q * (y - b) / hypot(x - a, y - b) ** 3 for a, b, q in CHARGES)
    e = hypot(ex, ey)
    return ex / e, ey / e


def line(angle, h=0.02):
    """Field line leaving +2q at this angle; returns points and whether it ends on -q."""
    x, y = 0.12 * cos(angle), 0.12 * sin(angle)
    pts = [(x, y)]
    while len(pts) < 2000:
        k1 = unit_field(x, y)
        k2 = unit_field(x + h / 2 * k1[0], y + h / 2 * k1[1])
        k3 = unit_field(x + h / 2 * k2[0], y + h / 2 * k2[1])
        k4 = unit_field(x + h * k3[0], y + h * k3[1])
        x += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        y += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        pts.append((x, y))
        if hypot(x - 1, y) < 0.13:
            return pts, True
        if hypot(x, y) > 12:
            return pts, False
    return pts, False


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<clipPath id="p"><rect x="{LEFT}" y="{TOP}" width="{RIGHT - LEFT}" height="{BOTTOM - TOP}"/></clipPath>',
       '<g clip-path="url(#p)">']
ended = 0
for i in range(16):
    pts, on_minus = line((i + 0.5) * pi / 8)
    ended += on_minus
    pix = [(OX + D * x, OY - D * y) for x, y in pts]
    pix = [p for p in pix if -40 < p[0] < 420 and -30 < p[1] < 360]
    keep = pix[::3 if on_minus else 10] + [pix[-1]]
    color = BLUE if on_minus else INK
    out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in keep)}" '
               f'fill="none" stroke="{color}" stroke-width="1.4"/>')
    j = min(len(pix) // 2, 38)                 # arrowhead part of the way along
    (x0, y0), (x1, y1) = pix[j - 2], pix[j]
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    out.append(f'<polygon points="{x1 + 6 * ux:.1f},{y1 + 6 * uy:.1f} {x1 - 3 * ux - 4 * uy:.1f},'
               f'{y1 - 3 * uy + 4 * ux:.1f} {x1 - 3 * ux + 4 * uy:.1f},{y1 - 3 * uy - 4 * ux:.1f}" fill="{color}"/>')
assert ended == 8, ended
out.append("</g>")
for x, r, color, plus in ((OX, 12, RED, 1), (OX + D, 9, BLUE, 0)):
    v = f"M{x} {OY - 5}v10" if plus else ""
    out.append(f'<circle cx="{x}" cy="{OY}" r="{r}" fill="{color}"/>'
               f'<path d="M{x - 5} {OY}h10{v}" stroke="#fff" stroke-width="2"/>')
xz = OX + D * sqrt(2) / (sqrt(2) - 1)
out.append(f'<path d="M{xz - 5:.1f} {OY - 5}l10 10m0 -10l-10 10" stroke="{RED}" stroke-width="2.2"/>')
out.append(text(xz, OY + 23, "E = 0", RED, "middle"))
out.append(text(OX, 16, "+2q", RED, "middle") + text(OX + D, 16, "−q", BLUE, "middle"))
out.append(text(186, 316, "lines ending on −q are blue", anchor="middle"))

# --- Right: ring ---
X0, X1, YB, YT = 432, 646, 280, 26
UMAX, EMAX = 4.0, 0.8


def px(u):
    return X0 + u / UMAX * (X1 - X0)


def py(e):
    return YB - e / EMAX * (YB - YT)


def ring(u):
    return u / (u * u + 1) ** 1.5


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(u):.1f} {YB}v4" for u in range(5))
           + "".join(f"M{X0} {py(e / 5):.1f}h-4" for e in range(5)) + f'" fill="none" stroke="{INK}"/>')
pts = " ".join(f"{px(i / 15):.1f},{py(ring(i / 15)):.1f}" for i in range(61))
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.2"/>')
u0 = 1 / sqrt(EMAX)
pts = " ".join(f"{px(u):.1f},{py(1 / u ** 2):.1f}" for u in (u0 + i * (4 - u0) / 40 for i in range(41)))
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 4"/>')
um = 1 / sqrt(2)
out.append(f'<path d="M{px(um):.1f} {YB}V{py(ring(um)):.1f}" stroke="{INK}" stroke-dasharray="2 3"/>'
           f'<circle cx="{px(um):.1f}" cy="{py(ring(um)):.1f}" r="4.5" fill="{RED}"/>')
out.append(text(px(um) + 3, YB - 8, "0.71"))
out.append(text(px(1.55), py(0.52), "point charge", BLUE))
out.append(text(px(0.12), py(0.43), "ring", RED))
for u in range(5):
    out.append(text(px(u), YB + 18, str(u), anchor="middle"))
for e in range(5):
    out.append(text(X0 - 8, py(e / 5) + 4.5, f"{e / 5:g}", anchor="end"))
out.append(text((X0 + X1) / 2, YB + 38, "distance along the axis, x / a", anchor="middle"))
out.append(f'<text transform="translate(390 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
           'field E, in units of Q / (4πε₀a²)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
