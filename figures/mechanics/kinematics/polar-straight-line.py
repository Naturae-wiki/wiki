"""Uniform motion along a straight line, described in polar coordinates.

The velocity (2 m/s to the left along y = 3 m) never changes, but its radial and transverse
components do, because the polar unit vectors turn with the position.
Used by content/mechanics/kinematics/kinematics-in-polar-coordinates.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/polar-straight-line.py
"""
from math import hypot
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def line(points, color=INK, width=1.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x, y, dx, dy, color, width=2.0, dash=""):
    """Arrow from the pixel (x, y) by (dx, dy), with a filled head."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    tx, ty = x + dx, y + dy
    bx, by = tx - 9 * ux, ty - 9 * uy
    line([(x, y), (bx, by)], color, width, dash)
    out.append(f'<polygon points="{tx:.1f},{ty:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
               f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def text(x, y, s, anchor="start", color=INK, size=12):
    if "<tspan" in s and anchor != "start":     # some renderers anchor each tspan separately
        width = 0.6 * size * len(sub_tags("<[^>]*>", "", s))
        x, anchor = x - (width / 2 if anchor == "middle" else width), "start"
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


D, V = 3.0, 2.0                 # distance of the line from the origin (m) and speed (m/s)
X0, Y0, S, SV = 330, 300, 55.0, 44.0    # origin, pixels per metre, pixels per m/s

line([(40, Y0), (640, Y0)], INK, 0.7)
line([(X0, Y0 + 12), (X0, 76)], INK, 0.7)
yl = Y0 - S * D
line([(20, yl), (640, yl)], INK, 1, "2 4")
for x in (4.0, 0.0, -4.0):
    r = hypot(x, D)
    c, s = x / r, D / r
    vr, vt = -V * c, V * s      # components of the velocity (-V, 0)
    px, py = X0 + S * x, yl
    line([(X0, Y0), (px, py)], INK, 0.8)
    er, et = (c, -s), (-s, -c)  # unit vectors in pixels
    arrow(px, py, -SV * V, 0, INK, 2.4)
    if abs(vr) > 1e-9:
        a = (px + SV * vr * er[0], py + SV * vr * er[1])
        b = (px + SV * vt * et[0], py + SV * vt * et[1])
        line([a, (px - SV * V, py), b], INK, 0.6, "2 3")
        arrow(px, py, SV * vr * er[0], SV * vr * er[1], RED, 2, "6 3")
        arrow(px, py, SV * vt * et[0], SV * vt * et[1], BLUE)
    dot(px, py)
    radial = f"radial {vr:+.1f}".replace("-", "−") if x else "radial 0"
    tx, ty = px + (-20 if x < 0 else 10 if x > 0 else 0), 46
    text(tx, ty - 16, f"{it('r')} = {r:g} m", "middle")
    text(tx, ty, radial, "middle", RED)
    text(tx, ty + 16, f"transverse {vt:.1f}", "middle", BLUE)
dot(X0, Y0)
text(X0 + 10, Y0 + 16, "origin")
text(X0 + 8, Y0 - 70, f"{it('d')} = 3 m")
text(20, 332, f"black: velocity {it('v')} = 2 m/s, the same everywhere; components in m/s", size=11)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
