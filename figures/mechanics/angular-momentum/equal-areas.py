"""Equal areas in equal times on an elliptical orbit of eccentricity 0.6.

Each shaded sector is swept in one sixth of the period, found by solving Kepler's equation, so
the two areas are equal. The velocity arrows at the two ends of the long axis are to scale.
Used by content/mechanics/angular-momentum/conservation-of-angular-momentum.md.
Run: python figures/mechanics/angular-momentum/equal-areas.py
"""
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def line(x1, y1, x2, y2, color=INK, w=1.0, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" stroke-width="{w}"{d}/>'


def arrow(x1, y1, x2, y2, color=INK, w=2.0):
    """Straight arrow in pixel coordinates."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    return (line(x1, y1, bx, by, color, w)
            + f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
              f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def save(width, height, body):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" '
            f'font-size="12" fill="none" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *body, "</svg>"]) + "\n",
                                                  encoding="utf-8")


E = 0.6                          # eccentricity
A = 215                          # semi-major axis in pixels
B = A * sqrt(1 - E * E)
CX, CY = 300, 192                # centre of the ellipse
SX = CX + E * A                  # the force centre, at the right-hand focus


def point(mean):
    """Position when a fraction mean / (2 pi) of the period has passed since closest approach."""
    u = mean
    for _ in range(60):          # Newton's method for u - E sin u = mean
        u -= (u - E * sin(u) - mean) / (1 - E * cos(u))
    return CX + A * cos(u), CY - B * sin(u)


def sector(middle, color, dash):
    pts = [(SX, CY)] + [point(middle + pi / 6 * i / 14) for i in range(-14, 15)]
    area = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2
    print(f"sector area: {area:.0f} px^2, ellipse / 6 = {pi * A * B / 6:.0f}")
    s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<polygon points="{s}" fill="{color}" fill-opacity="0.22" stroke="{color}" '
            f'stroke-width="1.5"{dash}/>')


out = [f'<ellipse cx="{CX}" cy="{CY}" rx="{A}" ry="{B:.1f}" stroke="{INK}" stroke-width="1.5"/>']
out.append(sector(0, RED, ""))
out.append(sector(pi, BLUE, ' stroke-dasharray="6 3"'))
out.append(line(CX - A, CY, CX + A, CY, INK, 1, "2 3"))
VP = 128                         # pixels for the speed at closest approach
VA = VP * (1 - E) / (1 + E)
out.append(arrow(CX + A, CY, CX + A, CY - VP, RED, 2.5))
out.append(arrow(CX - A, CY, CX - A, CY + VA, BLUE, 2.5))
for x in (CX + A, CX - A):
    out.append(f'<circle cx="{x}" cy="{CY}" r="5" fill="{INK}"/>')
out.append(f'<circle cx="{SX}" cy="{CY}" r="8" fill="{OCHRE}" stroke="{INK}"/>')
SUB_P = '<tspan font-size="11" dy="3">p</tspan>'
SUB_A = '<tspan font-size="11" dy="3">a</tspan>'
out.append(text(SX - 8, CY + 26, it("O"), "end"))
out.append(text((SX + CX + A) / 2, CY - 7, it("r") + SUB_P, "middle"))
out.append(text(CX - 30, CY - 7, it("r") + SUB_A, "middle"))
out.append(text(CX + A + 9, CY - VP + 14, it("v") + SUB_P, color=RED))
out.append(text(CX - A - 9, CY + VA - 2, it("v") + SUB_A, "end", BLUE))
out.append(text(CX + A + 12, CY + 5, "nearest point:"))
out.append(text(CX + A + 12, CY + 21, "fast, short radius"))
for i, words in enumerate(("farthest", "point:", "slow, long", "radius")):
    out.append(text(6, CY - 56 + 16 * i, words))
out.append(text(CX, 382, "shaded areas are equal: each is swept in 1/6 of the period", "middle"))
save(660, 392, out)
