"""Horizontal paths of fluid parcels on the rotating Earth, at latitude 45 degrees.

Left: with no pressure gradient a parcel of water moving at 0.20 m/s runs round an inertial
circle of radius V/|f|, clockwise in the northern hemisphere, anticlockwise in the southern one.
Right: air starting from rest under a constant pressure force towards the north follows a
cycloid and drifts at right angles to the force.
Used by content/fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/coriolis-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import atan2, cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
F = 2 * 2 * pi / 86164.1 * sin(pi / 4)  # Coriolis parameter, 1/s
V = 0.20                                # speed of the water, m/s
G = 1e-3 / 1.2                          # pressure force per unit mass of the air, m/s^2


def text(x, y, s, color=INK, anchor="middle", size=13):
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def head(x, y, ux, uy, color, s=9):
    """Arrowhead with its tip at (x, y), pointing along the unit vector (ux, uy) in pixels."""
    a, b = x - s * ux, y - s * uy
    return (f'<polygon points="{x:.1f},{y:.1f} {a - .4 * s * uy:.1f},{b + .4 * s * ux:.1f} '
            f'{a + .4 * s * uy:.1f},{b - .4 * s * ux:.1f}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color, width=2):
    n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    return (f'<path d="M{x0:.1f} {y0:.1f}L{x1 - 6 * ux:.1f} {y1 - 6 * uy:.1f}" stroke="{color}" '
            f'stroke-width="{width}"/>' + head(x1, y1, ux, uy, color))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none">']

# --- Left: inertial circles. Velocity (V cos ft, -V sin ft) north, (V cos ft, V sin ft) south ---
S1 = 26e-3                    # pixels per metre
R = V / F * S1
for xc, sign, color, dash, name in ((78, 1, RED, "", "northern"), (206, -1, BLUE, "6 4", "southern")):
    yc = 130
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{xc}" cy="{yc}" r="{R:.1f}" stroke="{color}" stroke-width="2"{d}/>')
    # position relative to the centre: (R sin ft, sign R cos ft), y northwards
    for a in (pi / 4, pi * 5 / 4):
        x, y = xc + R * sin(a), yc - sign * R * cos(a)
        ux, uy = cos(a), sign * sin(a)
        out.append(head(x + 5 * ux, y + 5 * uy, ux, uy, color, 12))
    out.append(text(xc, yc - R - 14, name, color))
    out.append(arrow(xc, yc, xc - R, yc, INK, 1))
    out.append(text(xc - R / 2 + 3, yc - 6, it("V/|f|")))
out.append(text(142, 20, "Water, no pressure gradient"))
y = 218
out.append(f'<path d="M116 {y}h{1000 * S1 * 2:.0f}m0 -4v8M116 {y - 4}v8" stroke="{INK}"/>')
out.append(text(142, y + 18, "2 km"))
out.append(text(142, 268, f"one turn in {2 * pi / F / 3600:.1f} h"))
out.append(text(142, 288, "at latitude 45°"))
# compass
out.append(arrow(18, 312, 18, 284, INK, 1) + arrow(18, 312, 46, 312, INK, 1))
out.append(text(18, 279, "N") + text(55, 316, "E"))

# --- Right: from rest under a northward force G. x = G/f^2 (s - sin s), y = G/f^2 (1 - cos s) ---
S2 = 0.29e-3
A = G / F ** 2 * S2
X0, Y0 = 318, 258
pts = " ".join(f"{X0 + A * (s - sin(s)):.1f},{Y0 - A * (1 - cos(s)):.1f}"
               for s in (i * 4 * pi / 90 for i in range(91)))
out.append(f'<path d="M{X0} 62V{Y0}h{4 * pi * A + 10:.0f}" stroke="{INK}" stroke-width=".8"/>')
out.append(f'<polyline points="{pts}" stroke="{RED}" stroke-width="2.2"/>')
for h in range(0, 34, 3):
    s = F * h * 3600
    out.append(f'<circle cx="{X0 + A * (s - sin(s)):.1f}" cy="{Y0 - A * (1 - cos(s)):.1f}" r="3" '
               f'fill="{RED}"/>')
out.append(f'<path d="M{X0} {Y0}V76" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append(head(X0, 64, 0, -1, BLUE, 12))
out.append(text(X0 + 10, 72, "without rotation", BLUE, "start"))
# forces at the top of the first arch, s = pi
xt, yt = X0 + A * pi, Y0 - 2 * A
out.append(arrow(xt, yt, xt, yt - 40, GREEN))
out.append(text(xt + 8, yt - 28, "pressure force", GREEN, "start"))
out.append(arrow(xt, yt, xt, yt + 80, INK))
out.append(text(xt + 8, yt + 62, "Coriolis force", INK, "start"))
out.append(text(480, 20, "Air from rest, constant pressure force to the north"))
out.append(arrow(X0 + 2 * pi * A - 40, 284, X0 + 2 * pi * A + 40, 284, RED))
out.append(text(X0 + 2 * pi * A, 306, f"mean drift {G / F:.1f} m/s to the east", RED))
out.append(f'<path d="M{X0 + 4 * pi * A - 58:.0f} 130h58m0 -4v8m-58 -8v8" stroke="{INK}"/>')
out.append(text(X0 + 4 * pi * A - 29, 150, "200 km"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
