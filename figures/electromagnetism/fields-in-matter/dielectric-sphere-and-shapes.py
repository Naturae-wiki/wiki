"""A dielectric sphere in a uniform field, and the field inside bodies of different shape.

Left: lines of D around and inside a sphere with relative permittivity 4. Outside, the flux
function is rho^2 (1 + 2 K R^3/r^3) / 2 with K = (er - 1)/(er + 2); inside, the field is uniform.
Right: field inside the body divided by the applied field against er, for a needle along the
field (1), a sphere (3/(er + 2)) and a flat slab across the field (1/er).
Used by content/electromagnetism/fields-in-matter/dielectrics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/fields-in-matter/dielectric-sphere-and-shapes.py
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
ER = 4.0
K = (ER - 1) / (ER + 2)
EPS = 'ε<tspan font-size="10" dy="3">r</tspan>'  # epsilon with a subscript r


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def height(z, s0):
    """Distance from the axis, at z, of the line that is at s0 far away (sphere radius 1)."""
    inside = s0 / sqrt(1 + 2 * K)
    if hypot(z, inside) <= 1:
        return inside
    lo, hi = 0.0, s0 + 1
    if abs(z) < 1:
        lo = sqrt(1 - z * z)
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** 2 * (1 + 2 * K / hypot(z, mid) ** 3) < s0 ** 2 else (lo, mid)
    return lo


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: sphere in a uniform field pointing right ---
CX, CY, R = 166, 142, 56
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{BLUE}" fill-opacity="0.15" stroke="{INK}" stroke-width="1.4"/>')
for i in range(-5, 6):
    s0 = abs(i) * 0.44
    pts = []
    for j in range(65):
        z = -2.8 + 5.6 * j / 64
        h = height(z, s0) if i else 0.0
        pts.append(f"{CX + R * z:.1f},{CY - (1 if i > 0 else -1) * R * h:.1f}")
    out.append(f'<polyline points="{" ".join(pts if i else (pts[0], pts[-1]))}" fill="none" stroke="{RED}" stroke-width="1.6"/>')
    for z in (-2.3, 2.2):
        h = height(z, s0) if i else 0.0
        out.append(f'<path d="M5 0L-4 -4V4z" transform="translate({CX + R * z:.1f} {CY - (1 if i > 0 else -1) * R * h:.1f})" fill="{RED}"/>')
for dy in (-0.467, -0.155, 0.155, 0.467):          # bound charge on the two caps
    x = sqrt(1 - dy * dy)
    out.append(text(CX - R * x + 9, CY + R * dy + 5, "−"))
    out.append(text(CX + R * x - 9, CY + R * dy + 5, "+"))
out.append(text(CX, 300, "lines of D, sphere of relative permittivity 4"))

# --- Right: field inside against er ---
X0, X1, YB, YT = 402, 644, 262, 20


def px(e):
    return X0 + (e - 1) / 9 * (X1 - X0)


def py(v):
    return YB - v / 1.1 * (YB - YT)


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(e):.1f} {YB}v4" for e in range(1, 11))
           + "".join(f"M{X0} {py(v):.1f}h-4" for v in (0, 0.5, 1)) + f'" fill="none" stroke="{INK}"/>')
for f, color, dash in ((lambda e: 1.0, GREEN, "2 4"), (lambda e: 3 / (e + 2), RED, ""),
                       (lambda e: 1 / e, BLUE, "8 4")):
    pts = " ".join(f"{px(1 + i / 5):.1f},{py(f(1 + i / 5)):.1f}" for i in range(46))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"{style}/>')
out.append(f'<circle cx="{px(4):.1f}" cy="{py(0.5):.1f}" r="4.5" fill="{RED}"/>')
out.append(text(px(3.6), py(0.92), "needle along the field", GREEN, "start"))
out.append(text(px(4.6), py(0.50), f"sphere: 3/({EPS}<tspan dy=\"-3\"> + 2)</tspan>", RED, "start"))
out.append(text(px(2.6), py(0.055), f"slab across the field: 1/{EPS}", BLUE, "start"))
for e in range(1, 11):
    out.append(text(px(e), YB + 18, str(e)))
for v in (0, 0.5, 1):
    out.append(text(X0 - 8, py(v) + 4.5, f"{v:g}", anchor="end"))
out.append(text((X0 + X1) / 2, YB + 40, "relative permittivity"))
out.append(f'<text transform="translate(360 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
           'field inside / applied field</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
