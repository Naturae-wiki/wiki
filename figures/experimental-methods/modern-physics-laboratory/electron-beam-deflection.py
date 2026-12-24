"""Two ways to measure e/m by deflecting an electron beam.

Left: a fine-beam tube, to scale. Electrons leave the gun to the right in a uniform field of
1.09 mT pointing out of the page; the circles are the orbits r = sqrt(2 V m / e) / B for three
accelerating voltages V. Right: Thomson's arrangement. Between the plates the electric force
bends the beam along a parabola, after which it flies straight; a magnetic field into the page
that cancels the electric force gives the dashed straight path. The deflection is computed for
E = 15 kV/m, plates 5 cm long and v = 2.5e7 m/s (tan of the angle = e E L / (m v^2)), and the
vertical scale is stretched by two.
Used by content/experimental-methods/modern-physics-laboratory/electron-charge-to-mass-ratio.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/modern-physics-laboratory/electron-beam-deflection.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 350
EM = 1.7588e11              # e/m in C/kg
B = 1.091e-3                # tesla
GX, GY = 150, 285           # exit of the electron gun, left panel
SCALE = 2100                # pixels per metre, left panel


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def head(x, y, dx, dy, color):
    """Arrowhead with its tip at (x, y), pointing along the unit vector (dx, dy)."""
    bx, by = x - 10 * dx, y - 10 * dy
    return (f'<polygon points="{x:.1f},{y:.1f} {bx - 4 * dy:.1f},{by + 4 * dx:.1f} '
            f'{bx + 4 * dy:.1f},{by - 4 * dx:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left: circular orbits ---
out.append(text(150, 18, "Magnetic field only"))
for i in range(6):
    for j in range(5):
        x, y = 25 + 50 * i, 50 + 50 * j
        out.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="none" stroke="{INK}" opacity="0.45"/>'
                   f'<circle cx="{x}" cy="{y}" r="1.3" opacity="0.45"/>')
for V, color, dash in ((100, GREEN, "2 4"), (200, BLUE, "7 4"), (300, RED, "")):
    r = sqrt(2 * V / EM) / B * SCALE
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{GX}" cy="{GY - r:.1f}" r="{r:.1f}" fill="none" stroke="{color}" '
               f'stroke-width="2.2"{style}/>')
    top = GY - 2 * r
    out.append(head(GX - 5, top, -1, 0, color))
    out.append(f'<rect x="{GX - 25}" y="{top + 7:.1f}" width="50" height="17" fill="#ffffff" '
               f'fill-opacity="0.85"/>' + text(GX, top + 20, f"{V} V", color=color))
out.append(f'<rect x="{GX - 52}" y="{GY - 9}" width="50" height="18" fill="#ffffff" '
           f'stroke="{INK}" stroke-width="1.5"/>' + text(GX - 27, GY + 5, "gun"))
out.append(text(150, 318, "field out of the page, 1.09 mT"))

# --- Right: crossed fields ---
X0, X1, XS, YB = 400, 510, 640, 165     # start and end of the plates, screen, beam axis
L, E, v = 0.05, 1.5e4, 2.5e7
k = EM * E / v**2                       # y'' in 1/m
sx = (X1 - X0) / L
out.append(text(510, 18, "Thomson: electric against magnetic"))
out.append(f'<path d="M{X0} {YB - 48}H{X1}M{X0} {YB + 48}H{X1}" stroke="{INK}" stroke-width="5"/>')
out.append(text((X0 + X1) / 2, YB - 58, "+ plate") + text((X0 + X1) / 2, YB + 70, "− plate"))
for i in range(4):
    x = X0 + 16 + 26 * i
    for y in (YB - 30, YB + 24):
        out.append(f'<path d="M{x - 4} {y - 4}l8 8m0 -8l-8 8" stroke="{INK}" opacity="0.5"/>')
curve = []
for i in range(21):
    s = L * i / 20
    curve.append(f"{X0 + s * sx:.1f},{YB - 2 * sx * k * s * s / 2:.1f}")
ye = YB - 2 * sx * k * L * L / 2
slope = 2 * k * L
ys = ye - slope * (XS - X1)
out.append(f'<path d="M352 {YB}H{XS}" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="7 4" '
           f'fill="none"/>')
out.append(f'<polyline points="352,{YB} {" ".join(curve)} {XS},{ys:.1f}" fill="none" '
           f'stroke="{RED}" stroke-width="2.2"/>')
n = sqrt(1 + slope**2)
out.append(head(600, ye - slope * (600 - X1), 1 / n, -slope / n, RED) + head(620, YB, 1, 0, BLUE))
out.append(head(388, YB, 1, 0, INK) + text(366, YB + 22, "beam"))
out.append(f'<path d="M{XS} {YB - 100}V{YB + 75}" stroke="{INK}" stroke-width="3"/>')
out.append(text(XS, YB + 92, "screen"))
out.append(text(522, ye - 32, "E only", "start", RED))
out.append(text(516, YB + 20, "E and B balanced", "start", BLUE))
out.append(text(510, 290, "crosses: magnetic field into the page"))
out.append(text(510, 310, "electric field points down, from + to −"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
