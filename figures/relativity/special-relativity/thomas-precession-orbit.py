"""Thomas precession: one step, and one turn on a circular orbit.

Left: the velocity turns by a small angle; the transverse change is dv for the laboratory and
gamma*dv for the co-moving frame, so the angles differ by the factor gamma (drawn for gamma = 2).
Right: a torque-free arrow carried round a circle at 0.6 c (gamma = 1.25), at steps of 45 degrees.
Its direction, in axes related to the laboratory by a pure boost, turns backwards by
(gamma - 1) * 45 = 11.25 degrees a step, so by 90 degrees in one turn.
Used by content/relativity/special-relativity/thomas-precession.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/thomas-precession-orbit.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 372
G = 1 / sqrt(1 - 0.6**2)


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def arrow(x0, y0, x1, y1, color, width=2.2, dash=""):
    n = sqrt((x1 - x0)**2 + (y1 - y0)**2)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x0:.1f} {y0:.1f}L{x1 - 7 * ux:.1f} {y1 - 7 * uy:.1f}" stroke="{color}" '
            f'stroke-width="{width}"{extra}/><polygon points="{x1:.1f},{y1:.1f} '
            f'{x1 - 10 * ux - 4.5 * uy:.1f},{y1 - 10 * uy + 4.5 * ux:.1f} '
            f'{x1 - 10 * ux + 4.5 * uy:.1f},{y1 - 10 * uy - 4.5 * ux:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left: the same turn in two frames ---
for y0, k, name, lab, ang, color, dash in (
        (150, 1, "Laboratory axes", "δv", "δθ", BLUE, ""),
        (318, 2, "Axes of the co-moving frame", "γ δv", "γ δθ", RED, "7 4")):
    x0, x1, dy = 24, 204, 44 * k
    out.append(text(x0, y0 - 104, name, anchor="start"))
    out.append(arrow(x0, y0, x1, y0, INK))
    out.append(arrow(x1, y0, x1, y0 - dy, color, 2.2))
    out.append(arrow(x0, y0, x1, y0 - dy, color, 2.2, dash))
    out.append(text(114, y0 + 19, "v"))
    out.append(text(x1 + 9, y0 - dy / 2 + 5, lab, color, "start"))
    r = 88
    a = dy / (x1 - x0)
    n = sqrt(1 + a * a)
    out.append(f'<path d="M{x0 + r} {y0}A{r} {r} 0 0 0 {x0 + r / n:.1f} {y0 - r * a / n:.1f}" fill="none" '
               f'stroke="{color}"/>')
    out.append(text(x0 + r + 6, y0 - r * a / 2 + 5, ang, color, "start"))
# --- Right: the orbit ---
CX, CY, R = 468, 186, 112
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-dasharray="2 4"/>')
for i in range(9):
    t = i * pi / 4
    s = pi / 2 - (G - 1) * t                       # direction of the carried arrow
    x, y = CX + R * cos(t), CY - R * sin(t)
    last = i == 8
    c, d = 25 * cos(s), -25 * sin(s)
    k = 0 if i in (0, 8) else 1                     # first and last share the starting point
    out.append(arrow(x - k * c, y - k * d, x + c * (2 - k), y + d * (2 - k), RED if last else BLUE, 2.8,
                     "7 4" if last else ""))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{INK}"/>')
out.append(text(CX + R + 8, CY - 56, "start", BLUE, "start"))
out.append(text(CX + R + 6, CY + 24, "after one", RED, "start"))
out.append(text(CX + R + 6, CY + 41, "turn", RED, "start"))
out.append(f'<path d="M{CX + 44} {CY + 14}A46 46 0 0 0 {CX - 30} {CY - 35}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
out.append(f'<polygon points="{CX - 36},{CY - 29} {CX - 32},{CY - 41} {CX - 24},{CY - 32}" fill="{INK}"/>')
out.append(text(CX - 4, CY + 4, "orbit"))
out.append(text(CX, 28, "Orbit at 0.6 c, no torque"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
