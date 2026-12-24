"""Orbits from the same start (r = 1, v = 0.7 across the radius) under three attractive central forces
of equal strength at r = 1: f = -1/r^2, -1/r and -r (unit mass). Integrated with the leapfrog rule.
In each panel the two shaded sectors are swept in equal times and have equal areas.
Used by content/mechanics/gravitation-and-central-forces/central-forces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/central-force-orbits.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 262


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript that returns to the baseline."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash="", fill="none", close=False, extra=""):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}{extra}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    tip = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, width) + line(tip, color, 1, "", color, True)


def dot(x, y, r=4, color=INK, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

V0, DT, S = 0.7, 0.002, 82       # launch speed, time step, pixels per unit length
SWEEP = 0.5                      # duration of each shaded sector


def path(n, t_max):
    """Leapfrog orbit for the attractive force r**n directed to the origin."""
    x, y, vx, vy = 1.0, 0.0, 0.0, V0
    pts = [(x, y)]
    for _ in range(round(t_max / DT)):
        g = -hypot(x, y) ** (n - 1)
        vx, vy = vx + g * x * DT / 2, vy + g * y * DT / 2
        x, y = x + vx * DT, y + vy * DT
        g = -hypot(x, y) ** (n - 1)
        vx, vy = vx + g * x * DT / 2, vy + g * y * DT / 2
        pts.append((x, y))
    return pts


# exponent, duration, centre column, second sector start, colour, title, two comments
PANELS = [
    (-2, 3.40, 82, 1.55, RED, f"{it('f')} ∝ 1/{it('r')}²", "closes: ellipse,", "centre at a focus"),
    (-1, 15.5, 330, 1.35, BLUE, f"{it('f')} ∝ 1/{it('r')}", "does not close:", "a rosette"),
    (1, 6.284, 560, 1.32, GREEN, f"{it('f')} ∝ {it('r')}", "closes: ellipse,", "centre in the middle"),
]
CY = 122
for n, t_max, cx, t2, color, title, c1, c2 in PANELS:
    pts = [(cx + S * x, CY - S * y) for x, y in path(n, t_max)]
    for t in (0, t2):
        i, j = round(t / DT), round((t + SWEEP) / DT)
        out.append(line([(cx, CY)] + pts[i:j:25] + [pts[j]], INK, 0.8, "", OCHRE, True, ' fill-opacity="0.4"'))
    out.append(line(pts[::40] + [pts[-1]], color, 1.8))
    out.append(dot(cx, CY, 3.5))
    out.append(dot(*pts[0], 4.5, color))
    x, y = pts[0]
    out.append(arrow(x, y - 6, x, y - 34, color, 1.6))
    mid = 330 if n == -1 else (110 if n == -2 else 560)
    out.append(text(mid, 20, title, color, "middle", ' font-size="14"'))
    out.append(text(mid, 234, c1, INK, "middle") + text(mid, 250, c2, INK, "middle"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
