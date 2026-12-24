"""Pressure along a Venturi tube.

Water flows at 2.36 L/s through a horizontal pipe that narrows from 50 mm to 25 mm and widens
again. Open vertical tubes show the gauge pressure as a height p/(rho g); the dash-dotted line is
the Bernoulli head p/(rho g) + v^2/(2 g), constant without friction. The speed at each section comes
from continuity. Heights are to scale among themselves, the pipe diameter is enlarged.
Used by content/fluid-dynamics/ideal-fluids/bernoullis-principle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/ideal-fluids/venturi-pressure-tubes.py
"""
from math import cos, hypot, pi
from pathlib import Path

W, H = 660, 380
G = 9.81
D1, D2, V1 = 0.050, 0.025, 1.2      # inlet and throat diameters (m), inlet speed (m/s)
P1 = 1.4                            # gauge pressure at the inlet, as metres of water
AXIS, UD, UH = 300, 1100, 150       # pipe axis row, pixels per metre of diameter and of height

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(pts, color=INK, w=1.5, dash=""):
    """Open polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>'


def area(pts, color, opacity=0.2, stroke="none"):
    """Filled polygon."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.5"/>'


def dot(x, y, color=INK, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    head = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")




def diameter(x):
    """Diameter at pixel column x: smooth contraction 210-290, throat, widening 370-490."""
    if x <= 210 or x >= 490:
        return D1
    if 290 <= x <= 370:
        return D2
    t = (x - 210) / 80 if x < 290 else (490 - x) / 120
    return D2 + (D1 - D2) * (1 + cos(pi * t)) / 2


def speed(x):
    return V1 * (D1 / diameter(x)) ** 2


HEAD = P1 + V1 ** 2 / (2 * G)       # total head, m


def level(x):
    """Pixel row of the water in a tube at column x."""
    return AXIS - UH * (HEAD - speed(x) ** 2 / (2 * G))


xs = list(range(60, 631, 6))
top = [(x, AXIS - UD * diameter(x) / 2) for x in xs]
bot = [(x, AXIS + UD * diameter(x) / 2) for x in xs]
out = [text(330, 24, "Water, 2.36 L/s, pipe 50 mm, throat 25 mm")]
out += [area(top + bot[::-1], BLUE, 0.2) + line(top, INK, 2) + line(bot, INK, 2)]
hy = AXIS - UH * HEAD
out.append(line([(60, hy), (630, hy)], RED, 1.6, "9 3 2 3"))
out.append(text(447, hy - 9, "pressure head + speed head", RED))
out.append(line([(x, level(x)) for x in xs], BLUE, 1.5, "5 4"))
for x in (130, 330, 560):
    r = AXIS - UD * diameter(x) / 2
    out.append(f'<rect x="{x - 7}" y="{level(x):.1f}" width="14" height="{r - level(x) + 1:.1f}" fill="{BLUE}" fill-opacity="0.45"/>')
    out.append(line([(x - 7, r), (x - 7, 46)], INK, 1.5) + line([(x + 7, r), (x + 7, 46)], INK, 1.5))
# level difference between the wide part and the throat
hi, lo = level(130), level(330)
out.append(line([(340, hi), (362, hi)], INK, 1))
out.append(arrow(351, (hi + lo) / 2, 351, hi, INK, 1.4) + arrow(351, (hi + lo) / 2, 351, lo, INK, 1.4))
out.append(text(357, hi + 58, f"{(speed(330) ** 2 - V1 ** 2) / (2 * G):.2f} m", INK, "start"))
out.append(text(146, hi + 60, "p₁", INK, "start") + text(318, lo - 10, "p₂", INK, "end"))
out.append(arrow(75, AXIS, 75 + 14 * V1, AXIS, RED, 2.4) + text(118, AXIS + 5, "1.2 m/s", RED, "start"))
out.append(arrow(280, AXIS, 280 + 14 * speed(330), AXIS, RED, 2.4) + text(320, AXIS + 32, "4.8 m/s", RED))
out.append(arrow(505, AXIS, 505 + 14 * V1, AXIS, RED, 2.4) + text(548, AXIS + 5, "1.2 m/s", RED, "start"))
out.append(text(330, 366, "Blue dashes: height of water in a tube placed at each point. Red arrows: speed."))
write(out)
