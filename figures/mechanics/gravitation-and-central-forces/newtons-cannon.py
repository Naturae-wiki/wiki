"""Newton's cannon: paths of bodies launched horizontally at several speeds from 1.2 Earth radii.
Used by content/mechanics/gravitation-and-central-forces/circular-orbits.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/newtons-cannon.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash="", fill="none", close=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2, dash=""):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    tip = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, width, dash) + line(tip, color, 1, "", color, True)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

CX, CY, S = 420, 130, 78     # centre of the Earth and pixels per Earth radius
R0 = 1.2                    # launch distance, in Earth radii
# speed / circular speed, colour, dash pattern, label, outcome
SHOTS = [(0.5, OCHRE, "2 4", "0.50", "hits the ground"), (0.75, GREEN, "8 4", "0.75", "hits the ground"),
         (1.0, RED, "", "1", "circle"), (1.15, BLUE, "10 3 2 3", "1.15", "ellipse, launch at perigee")]


def orbit(v):
    """Points of the orbit until it closes or reaches the ground; the launch point is at the top."""
    e, p = abs(v * v - 1), R0 * v * v
    sign = 1 if v >= 1 else -1          # launch at perigee if fast, at apogee if slow
    pts = []
    for i in range(721):
        th = 2 * pi * i / 720
        r = p / (1 + sign * e * cos(th))
        pts.append((CX + S * r * sin(th), CY - S * r * cos(th)))
        if r < 1:
            return pts[::9] + [pts[-1]]
    return pts[::12]


out.append(f'<circle cx="{CX}" cy="{CY}" r="{S}" fill="{INK}" fill-opacity="0.12" stroke="{INK}"/>')
out.append(text(CX, CY + 4, "Earth", anchor="middle"))
for v, color, dash, *_ in SHOTS:
    pts = orbit(v)
    out.append(line(pts, color, 2.2, dash))
    if v < 1:
        x, y = pts[-1]
        out.append(line([(x - 4, y - 4), (x + 4, y + 4)], color) + line([(x - 4, y + 4), (x + 4, y - 4)], color))
top = CY - R0 * S
out.append(line([(CX, CY - S), (CX, top)], INK, 3))
out.append(f'<circle cx="{CX}" cy="{top:.1f}" r="4.5" fill="{INK}"/>')
out.append(arrow(CX, top, CX + 62, top, INK, 2))
out.append(text(CX + 68, top + 1, "launch"))
# Legend
for i, (v, color, dash, name, end) in enumerate(SHOTS):
    y = 40 + 36 * i
    out.append(line([(20, y), (52, y)], color, 2.2, dash))
    out.append(text(60, y + 4, f"{name} × {it('v')}", color)
               .replace("</text>", f'<tspan dy="4" font-size="11">circ</tspan></text>'))
    out.append(text(60, y + 19, end))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
