"""Solutions of the orbit equation, with u = 1/r in units of 1/p. Solid: inverse-square force,
u = 1 + e cos(theta), e = 0.6. Dashed: with a small attractive inverse-cube force added,
u = 1 + e cos(gamma theta), gamma = 0.9. Left: u against theta. Right: the same curves as orbits.
Used by content/mechanics/gravitation-and-central-forces/orbit-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/orbit-equation-u-and-r.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300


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

ECC, GAMMA = 0.6, 0.9
X0, X1, Y0, Y1 = 50, 350, 252, 34
CX, CY, S = 555, 148, 40            # centre of force and pixels per p


def px(deg):
    return X0 + deg / 720 * (X1 - X0)


def py(u):
    return Y0 - u / 1.8 * (Y0 - Y1)


def u_of(deg, g):
    return 1 + ECC * cos(g * radians(deg))


def place(deg, g):
    r = S / u_of(deg, g)
    return CX + r * cos(radians(deg)), CY - r * sin(radians(deg))


out.append(line([(X0, Y1), (X0, Y0), (X1, Y0)], INK, 1))
for d in range(0, 721, 180):
    out.append(line([(px(d), Y0), (px(d), Y0 + 4)], INK, 1) + text(px(d), Y0 + 17, f"{d}°", INK, "middle"))
for u in (0, 0.5, 1, 1.5):
    out.append(line([(X0 - 4, py(u)), (X0, py(u))], INK, 1) + text(X0 - 7, py(u) + 4, f"{u:g}", INK, "end"))
out.append(line([(X0, py(1)), (X1, py(1))], INK, 0.8, "2 3"))
out.append(line([(px(d), py(u_of(d, GAMMA))) for d in range(0, 721, 12)], RED, 1.6, "6 4"))
out.append(line([(px(d), py(u_of(d, 1))) for d in range(0, 721, 12)], BLUE, 2.2))
out.append(line([place(d, GAMMA) for d in range(0, 721, 8)], RED, 1.6, "6 4"))
out.append(line([place(d, 1) for d in range(0, 360, 6)], BLUE, 2.2, "", "none", True))
out.append(dot(CX, CY, 3.5))
# the solid curve at 0 and 180 degrees, the dashed one at its next closest approach, 400 degrees
for name, d, g, color in (("A", 0, 1, BLUE), ("B", 180, 1, BLUE), ("C", 360 / GAMMA, GAMMA, RED)):
    x, y = place(d, g)
    out.append(dot(px(d), py(u_of(d, g)), 4, color) + dot(x, y, 4, color))
    dx, dy = {"A": (13, -7), "B": (0, 18), "C": (5, -7)}[name]
    out.append(text(px(d) + dx, py(u_of(d, g)) + dy, name, color, "middle"))
    dx, dy, side = {"A": (-5, 15, "end"), "B": (-9, 4, "end"), "C": (5, -9, "start")}[name]
    out.append(text(x + dx, y + dy, name, color, side))
out.append(text((X0 + X1) / 2, 290, f"polar angle {it('θ')}", INK, "middle"))
out.append(text(8, 20, f"{it('u')} = 1/{it('r')}, in units of 1/{it('p')}"))
out.append(text(530, 20, "the same solutions as orbits", INK, "middle"))
out.append(line([(420, 270), (446, 270)], BLUE, 2.2) + text(452, 274, "inverse square"))
out.append(line([(420, 289), (446, 289)], RED, 1.6, "6 4") + text(452, 293, "with a small inverse cube added"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
