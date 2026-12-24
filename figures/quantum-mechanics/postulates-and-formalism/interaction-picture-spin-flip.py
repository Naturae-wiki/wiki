"""A spin one-half driven on resonance, in the Schrodinger and in the interaction picture.

Left: the spin direction seen from above (along the static field) during the first quarter of the
flip, for a drive 20 times weaker than the static field (Omega = omega / 20).
Right: exact flip probability sin^2(Omega t / 2) and the first-order estimate (Omega t / 2)^2.
Used by content/quantum-mechanics/postulates-and-formalism/interaction-picture.md.

Run: python figures/quantum-mechanics/postulates-and-formalism/interaction-picture-spin-flip.py
"""

from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 320
CX, CY, R = 158, 156, 116        # left panel: centre and radius of the sphere seen from above
RATIO = 20                       # omega / Omega
X0, X1, Y0, Y1 = 380, 640, 262, 34   # right panel


def text(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


def poly(points, style):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" {style}/>'


def seen(theta, schrodinger):
    """Pixel position of the tip of the spin after the drive has turned it by theta = Omega t."""
    x, y = 0.0, -sin(theta)                       # interaction picture: rotation about x
    if schrodinger:                               # add the free rotation about z by omega t
        a = RATIO * theta
        x, y = x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)
    return CX + R * x, CY - R * y


MID = 'text-anchor="middle"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']

# --- Left ---
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<path d="M{CX - R - 8} {CY}H{CX + R + 12}M{CX} {CY + R + 8}V{CY - R - 8}" stroke="{INK}" opacity="0.45"/>')
n = 400
out.append(poly([seen(pi / 2 * j / n, True) for j in range(n + 1)], f'stroke="{BLUE}" stroke-width="1.6"'))
out.append(poly([seen(0, False), seen(pi / 2, False)], f'stroke="{RED}" stroke-width="3" stroke-dasharray="8 4"'))
ex, ey = seen(pi / 2, False)
out.append(f'<circle cx="{CX}" cy="{CY}" r="4.5"/><rect x="{ex - 5:.1f}" y="{ey - 5:.1f}" width="10" height="10" fill="{RED}"/>')
out.append(text(CX + R + 18, CY + 4, "x") + text(CX + 7, CY - R - 5, "y"))
out.append(f'<path d="M20 292h26" stroke="{BLUE}" stroke-width="1.6"/>' + text(52, 296, "Schrödinger picture"))
out.append(f'<path d="M20 311h26" stroke="{RED}" stroke-width="3" stroke-dasharray="8 4"/>' + text(52, 315, "interaction picture"))
out.append(text(CX, 16, "spin direction seen along the field", MID))


# --- Right ---
def px(u):
    """u = Omega t / pi"""
    return X0 + u / 2 * (X1 - X0)


def py(p):
    return Y0 - p / 1.15 * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(1):.1f}H{X1}" stroke="{INK}" stroke-dasharray="1 3"/>')
out.append(poly([(px(j / 50), py(sin(pi * j / 100) ** 2)) for j in range(101)], f'stroke="{BLUE}" stroke-width="2"'))
top = 1.07 ** 0.5 * 2 / pi
out.append(poly([(px(top * j / 40), py((pi * top * j / 80) ** 2)) for j in range(41)],
                f'stroke="{RED}" stroke-width="2" stroke-dasharray="6 3"'))
for u, lab in ((0, "0"), (0.5, "π/2"), (1, "π"), (1.5, "3π/2"), (2, "2π")):
    out.append(f'<path d="M{px(u):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(u), Y0 + 18, lab, MID))
for p in (0, 0.5, 1):
    out.append(f'<path d="M{X0} {py(p):.1f}h-4" stroke="{INK}"/>' + text(X0 - 7, py(p) + 4, p, 'text-anchor="end"'))
out.append(text((X0 + X1) / 2, Y0 + 40, "drive angle Ωt", MID))
out.append(f'<text transform="translate(344 {(Y0 + Y1) / 2:.0f}) rotate(-90)" {MID}>flip probability</text>')
out.append(text(px(0.60), 26, "first order", f'fill="{RED}" {MID}'))
out.append(text(px(1.0), py(0.8), "exact", f'fill="{BLUE}" {MID}'))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
