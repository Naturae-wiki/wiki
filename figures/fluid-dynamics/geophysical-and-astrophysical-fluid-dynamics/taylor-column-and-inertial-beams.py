"""Two faces of the stiffness of a rotating fluid.

Left: a puck dragged slowly over the floor of a rotating tank carries a column of fluid with it.
Top, section through the axis; bottom, the flow near the surface seen from above in the frame of
the puck, drawn as the ideal plane flow past a cylinder.
Right: directions in which inertial waves leave a small body that oscillates at frequency omega.
The beams make with the axis the angle arcsin(omega / 2 Omega).
Used by content/fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/rotating-flows.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import asin, cos, hypot, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 350


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def arrow(x0, y0, x1, y1, color, width=1.8, s=9):
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    a, b = x1 - s * ux, y1 - s * uy
    return (f'<path d="M{x0:.1f} {y0:.1f}L{a:.1f} {b:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<polygon points="{x1:.1f},{y1:.1f} {a - .4 * s * uy:.1f},{b + .4 * s * ux:.1f} '
            f'{a + .4 * s * uy:.1f},{b - .4 * s * ux:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

# --- Left, top: section of the tank ---
XC, A = 140, 26                      # centre and radius of the puck, px
out.append(text(XC, 16, "Side view"))
out.append(f'<path d="M20 42V160H260V42" stroke="{INK}" stroke-width="2"/>')
out.append(f'<path d="M20 56H260" stroke="{BLUE}" stroke-width="1.5"/>')
out.append(f'<rect x="{XC - A}" y="56" width="{2 * A}" height="94" fill="{RED}" fill-opacity=".13"/>')
out.append(f'<path d="M{XC - A} 56V150M{XC + A} 56V150" stroke="{RED}" stroke-width="1.6" '
           f'stroke-dasharray="6 4"/>')
out.append(f'<rect x="{XC - A}" y="150" width="{2 * A}" height="10" fill="{INK}"/>')
out.append(arrow(XC + A, 155, XC + A + 38, 155, INK))
out.append(text(XC + A + 42, 148, "puck", INK, "start"))
out.append(text(XC, 108, "column", RED))
out.append(arrow(44, 132, 44, 82, GREEN))
out.append(text(54, 100, it("Ω"), GREEN, "start"))

# --- Left, bottom: plane flow past the column, psi = y (1 - A^2 / r^2) ---
YC = 262
out.append(text(XC, 194, "From above, near the surface"))
for psi in (-54, -36, -20, -7, 7, 20, 36, 54):
    pts = []
    for i in range(-12, 13):
        x, y = i * 10, psi
        for _ in range(60):          # solve y = psi / (1 - A^2 / r^2) by damped iteration
            y = .5 * y + .5 * (psi + y * A * A / (x * x + y * y))
        pts.append(f"{XC + x:.0f},{YC - y:.1f}")
    out.append(f'<polyline points="{" ".join(pts)}" stroke="{BLUE}" stroke-width="1.2"/>')
for psi in (-54, -20, 20, 54):
    y = psi
    for _ in range(60):
        y = .5 * y + .5 * (psi + y * A * A / (90 ** 2 + y * y))
    out.append(arrow(XC + 90, YC - y, XC + 80, YC - y, BLUE, 1.2))
out.append(f'<circle cx="{XC}" cy="{YC}" r="{A}" fill="{RED}" fill-opacity=".13" stroke="{RED}" '
           f'stroke-width="1.6" stroke-dasharray="6 4"/>')
out.append(text(XC, 342, "the water flows round the column"))

# --- Right: beams ---
X, Y, L = 462, 194, 128
out.append(text(X, 16, "Waves from a small oscillating body"))
out.append(f'<path d="M{X} {Y + L + 8}V40" stroke="{INK}" stroke-width=".9" stroke-dasharray="2 3"/>')
out.append(arrow(X - 150, 100, X - 150, 50, GREEN))
out.append(text(X - 140, 72, it("Ω"), GREEN, "start"))
for ratio, color, dash in ((.1, RED, ""), (.5, BLUE, "9 4"), (.9, INK, "3 3")):
    b = asin(ratio)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    path = ""
    for sx in (-1, 1):
        for sy in (-1, 1):
            path += f"M{X + 9 * sx * sin(b):.1f} {Y + 9 * sy * cos(b):.1f}l{sx * L * sin(b):.1f} {sy * L * cos(b):.1f}"
    out.append(f'<path d="{path}" stroke="{color}" stroke-width="2.4"{d}/>')
    for sx in (-1, 1):
        for sy in (-1, 1):
            r = L + 9
            x1, y1 = X + sx * r * sin(b), Y + sy * r * cos(b)
            out.append(arrow(x1, y1, x1 + sx * 10 * sin(b), y1 + sy * 10 * cos(b), color, 1, 10))
out.append(f'<circle cx="{X}" cy="{Y}" r="7" fill="{INK}"/>')
out.append(text(X + 26, 48, f"{it('ω')} = 0.1 (2{it('Ω')})", RED, "start"))
out.append(text(X + 80, 90, f"0.5 (2{it('Ω')})", BLUE, "start"))
out.append(text(X + 118, 162, f"0.9 (2{it('Ω')})", INK, "start"))
out.append(text(X - 104, Y + 0, "energy flows", INK) + text(X - 104, Y + 16, "outwards", INK))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
