"""When does a tilted block tip over? The vertical through the centre of gravity decides.

A uniform block 0.60 m wide and 1.80 m high stands on a rough slope at three angles: below, at
and above the critical angle arctan(0.30 / 0.90) = 18.4 degrees.
Used by content/mechanics/angular-momentum/center-of-gravity.md.
Run: python figures/mechanics/angular-momentum/tilted-block.py
"""
from math import atan2, cos, degrees, hypot, radians, sin, tan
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


HALF, HIGH = 0.30, 0.90          # half-width of the base and height of G above it, in metres
S = 84                           # pixels per metre
CRIT = degrees(atan2(HALF, HIGH))
PANELS = [(10.0, "stands", GREEN), (CRIT, "on the point of tipping", OCHRE), (27.0, "tips over", RED)]

out = []
for k, (deg, verdict, color) in enumerate(PANELS):
    a = radians(deg)
    px, py = 122 + 216 * k, 212  # lower edge P of the base
    # u points up the slope (to the left), n away from it; screen y runs downwards
    ux, uy, nx, ny = -cos(a), -sin(a), sin(a), -cos(a)

    def at(along, up):
        return px + S * (along * ux + up * nx), py + S * (along * uy + up * ny)

    x1, x2 = px - 88, px + 90    # the slope
    out.append(line(x1, py - 88 * tan(a), x2, py + 90 * tan(a), INK, 2))
    out.append(line(x2 - 62, py + 90 * tan(a), x2, py + 90 * tan(a), INK, 1, "2 3"))
    out.append(text(x2 - 66, py + 90 * tan(a) + 4, it("α"), "end"))
    corners = " ".join("%.1f,%.1f" % at(*c) for c in ((0, 0), (0.6, 0), (0.6, 1.8), (0, 1.8)))
    out.append(f'<polygon points="{corners}" fill="{color}" fill-opacity="0.15" stroke="{INK}" '
               f'stroke-width="1.5"/>')
    gx, gy = at(HALF, HIGH)
    foot = py + (gx - px) * tan(a)
    out.append(line(gx, gy, gx, foot, color, 1.5, "4 3"))
    out.append(arrow(gx, gy, gx, gy + 50, color, 2.5))
    out.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="4" fill="{INK}"/>')
    out.append(f'<circle cx="{px}" cy="{py}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    out.append(text(gx - 7, gy - 5, it("G"), "end"))
    out.append(text(px - 4, py + 19, it("P"), "end"))
    out.append(text(px - 10, 282, f'{it("α")} = {deg:.1f}°: {verdict}', "middle"))
save(660, 294, out)
