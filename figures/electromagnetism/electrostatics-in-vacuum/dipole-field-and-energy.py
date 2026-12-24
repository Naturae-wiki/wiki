"""Ideal electric dipole: field lines, torque in a uniform field, and energy against angle.

Left: field lines r = L sin^2(theta) of a dipole pointing up, for several L; the arrowheads follow
the computed field (E_r, E_theta) proportional to (2 cos(theta), sin(theta)).
Right: the forces +qE and -qE on a dipole at 50 degrees to the field, and U = -pE cos(theta).
Used by content/electromagnetism/electrostatics-in-vacuum/electric-dipole.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/dipole-field-and-energy.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 340
CX, CY = 170, 166
LEFT, RIGHT, TOP, BOTTOM = 8, 332, 8, 324


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def head(x, y, ux, uy, color, s=10):
    """Filled arrowhead with its tip at (x, y), pointing along the unit vector (ux, uy)."""
    bx, by, h = x - s * ux, y - s * uy, 0.42 * s
    return (f'<polygon points="{x:.1f},{y:.1f} {bx - h * uy:.1f},{by + h * ux:.1f} '
            f'{bx + h * uy:.1f},{by - h * ux:.1f}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color, w=2, dash=""):
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x0:.1f} {y0:.1f}L{x1 - 8 * ux:.1f} {y1 - 8 * uy:.1f}" stroke="{color}" '
            f'stroke-width="{w}"{style}/>' + head(x1, y1, ux, uy, color))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<clipPath id="p"><rect x="{LEFT}" y="{TOP}" width="{RIGHT - LEFT}" height="{BOTTOM - TOP}"/></clipPath>',
       '<g clip-path="url(#p)">']
out.append(f'<path d="M{LEFT} {CY}H{RIGHT}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 4"/>')
for size in (52, 95, 150, 270, 560):
    for side in (1, -1):
        pts = []
        for i in range(61):
            th = pi * i / 60
            r = size * sin(th) ** 2
            x, y = CX + side * r * sin(th), CY - r * cos(th)
            if -30 < x < 380 and -40 < y < 380:
                pts.append((x, y))
            elif pts:
                break
        # large loops leave the frame: their lower half is drawn as a separate line
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        out.append(f'<polyline points="{d}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
        if max(abs(x - CX) for x, _ in pts) < size * 0.98:
            d = " ".join(f"{x:.1f},{2 * CY - y:.1f}" for x, y in pts)
            out.append(f'<polyline points="{d}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
        # arrowheads along the computed field direction
        angles = (90,) if size < 162 else (31, 149) if size == 270 else (21, 159)
        for deg in angles:
            th = radians(deg)
            r = size * sin(th) ** 2
            er, et = 2 * cos(th), sin(th)
            ex, ey = side * (er * sin(th) + et * cos(th)), er * cos(th) - et * sin(th)
            e = hypot(ex, ey)
            ux, uy = ex / e, -ey / e
            out.append(head(CX + side * r * sin(th) + 5 * ux, CY - r * cos(th) + 5 * uy, ux, uy, BLUE))
out.append(arrow(CX, BOTTOM, CX, TOP + 2, BLUE, 1.5))
out.append("</g>")
out.append(arrow(CX, CY + 20, CX, CY - 22, RED, 5))
out.append(f'<rect x="{CX + 7}" y="{CY - 19}" width="13" height="16" fill="#fff" fill-opacity="0.9"/>')
out.append(text(CX + 9, CY - 6, "p", RED, extra=' font-weight="bold"'))

# --- Top right: torque ---
MX, MY, HALF, A = 510, 76, 46, radians(50)
for y in (16, 136):
    out.append(arrow(390, y, 640, y, BLUE, 1.2, "7 4"))
out.append(text(388, 34, "field E", BLUE))
dx, dy = HALF * cos(A), -HALF * sin(A)
out.append(f'<path d="M{MX} {MY}H{MX + 62}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 3"/>')
out.append(f'<path d="M{MX - dx:.1f} {MY - dy:.1f}L{MX + dx:.1f} {MY + dy:.1f}" stroke="{RED}" stroke-width="4"/>')
out.append(f'<path d="M{MX + 24} {MY}A24 24 0 0 0 {MX + 24 * cos(A):.1f} {MY - 24 * sin(A):.1f}" fill="none" stroke="{INK}"/>')
out.append(text(MX + 28, MY - 7, "θ"))
out.append(arrow(MX + dx, MY + dy, MX + dx + 62, MY + dy, INK, 2.4))
out.append(arrow(MX - dx, MY - dy, MX - dx - 62, MY - dy, INK, 2.4))
for s, color in ((1, RED), (-1, BLUE)):
    x, y = MX + s * dx, MY + s * dy
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{color}"/>'
               f'<path d="M{x - 4:.1f} {y:.1f}h8{"m-4 -4v8" if s > 0 else ""}" stroke="#fff" stroke-width="2"/>')
out.append(text(MX + dx + 68, MY + dy + 5, "+qE") + text(MX - dx - 68, MY - dy + 5, "−qE", anchor="end"))

# --- Bottom right: energy ---
X0, X1, YB, YT = 420, 640, 292, 172


def px(deg):
    return X0 + deg / 180 * (X1 - X0)


def py(u):
    return (YB + YT) / 2 - u * (YB - YT) / 2 / 1.1


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(d):.1f} {YB}v4" for d in (0, 90, 180))
           + "".join(f"M{X0} {py(u):.1f}h-4" for u in (-1, 0, 1)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(0)}H{X1}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 4"/>')
curve = " ".join(f"{px(d):.1f},{py(-cos(radians(d))):.1f}" for d in range(0, 181, 6))
out.append(f'<polyline points="{curve}" fill="none" stroke="{RED}" stroke-width="2.2"/>')
out.append(f'<circle cx="{px(50):.1f}" cy="{py(-cos(A)):.1f}" r="4.5" fill="{RED}"/>')
out.append(text(px(50) + 9, py(-cos(A)) + 10, "dipole above"))
for d in (0, 90, 180):
    out.append(text(px(d), YB + 18, f"{d}°", anchor="middle"))
for u in (-1, 0, 1):
    out.append(text(X0 - 8, py(u) + 4.5, f"{u}".replace("-", "−"), anchor="end"))
out.append(text((X0 + X1) / 2, YB + 36, "angle θ between p and E", anchor="middle"))
out.append(f'<text transform="translate(384 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">energy U / pE</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
