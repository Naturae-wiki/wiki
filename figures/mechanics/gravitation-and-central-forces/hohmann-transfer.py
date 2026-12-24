"""Hohmann transfer from low Earth orbit (r1 = 6.67e6 m) to geostationary orbit (r2 = 4.22e7 m).
Left: the orbits, to scale. Right: speed against distance from the vis-viva equation; the two burns
are the vertical arrows.
Used by content/mechanics/gravitation-and-central-forces/orbital-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/hohmann-transfer.py
"""
from math import cos, hypot, pi, sin, sqrt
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

GM, R1, R2 = 3.986e14, 6.67e6, 4.22e7
A = (R1 + R2) / 2


def speed(r, a):
    """Vis-viva speed in km/s."""
    return sqrt(GM * (2 / r - 1 / a)) / 1000


# --- Left: geometry ---
CX, CY, S = 150, 152, 118 / R2
ecc = (R2 - R1) / (R2 + R1)
for r, color, dash in ((R1, BLUE, ""), (R2, GREEN, "8 4")):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{CX}" cy="{CY}" r="{r * S:.1f}" fill="none" stroke="{color}" stroke-width="2"{dashes}/>')
half = []
for i in range(41):
    th = pi * i / 40
    r = A * (1 - ecc ** 2) / (1 + ecc * cos(th)) * S
    half.append((CX + r * cos(th), CY - r * sin(th)))
out.append(line(half, RED, 2.4) + line([(x, 2 * CY - y) for x, y in half], RED, 1, "2 4"))
out.append(dot(CX, CY, 4))
out.append(dot(*half[0], 4, RED) + dot(*half[-1], 4, RED))
out.append(arrow(half[0][0], CY, half[0][0], CY - 42, INK, 1.6) + arrow(half[-1][0], CY, half[-1][0], CY + 34, INK, 1.6))
out.append(text(half[0][0] + 8, CY + 4, "burn 1") + text(half[-1][0] + 9, CY + 22, "burn 2"))
out.append(text(CX, 20, "seen from above the orbital plane", INK, "middle"))
out.append(text(CX + 26, 226, "geostationary", GREEN, "middle") + text(CX - 26, CY + 4, "low orbit", BLUE, "end"))
out.append(text(CX - 40, CY - 60, "transfer", RED, "middle"))

# --- Right: speed against distance ---
X0, X1, Y0, Y1 = 345, 640, 250, 34


def px(r):
    return X0 + r / 4.8e7 * (X1 - X0)


def py(v):
    return Y0 - v / 11.5 * (Y0 - Y1)


out.append(line([(X0, Y1), (X0, Y0), (X1, Y0)], INK, 1))
for r in range(0, 41, 10):
    out.append(line([(px(r * 1e6), Y0), (px(r * 1e6), Y0 + 4)], INK, 1) + text(px(r * 1e6), Y0 + 17, r, INK, "middle"))
for v in range(0, 11, 2):
    out.append(line([(X0 - 4, py(v)), (X0, py(v))], INK, 1) + text(X0 - 7, py(v) + 4, v, INK, "end"))
circ = [6.37e6 + (4.7e7 - 6.37e6) * (i / 30) ** 1.5 for i in range(31)]
out.append(line([(px(r), py(speed(r, r))) for r in circ], INK, 1.4, "5 4"))
tran = [R1 + (R2 - R1) * (i / 30) ** 1.5 for i in range(31)]
out.append(line([(px(r), py(speed(r, A))) for r in tran], RED, 2.4))
for r, color in ((R1, BLUE), (R2, GREEN)):
    lo, hi = sorted((speed(r, r), speed(r, A)))
    a, b = (speed(r, r), speed(r, A)) if r == R1 else (speed(r, A), speed(r, r))
    out.append(arrow(px(r), py(a), px(r), py(b), INK, 1.8) + dot(px(r), py(speed(r, r)), 4, color))
out.append(text(px(R1) + 10, py(10.1), f"burn 1: +{speed(R1, A) - speed(R1, R1):.2f} km/s"))
out.append(text(px(R2) + 10, py(4.8), f"burn 2: +{speed(R2, R2) - speed(R2, A):.2f} km/s", INK, "end"))
out.append(text(px(1.7e7), py(6.3), "circular orbits") + line([(px(1.68e7), py(6.3)), (px(1.35e7), py(speed(1.35e7, 1.35e7)) - 2)], INK, 0.8) + text(px(1.15e7), py(2.0), "transfer ellipse", RED))
out.append(line([(px(1.95e7), py(2.7)), (px(2.05e7), py(speed(2.05e7, A)) + 3)], RED, 0.8))
out.append(text((X0 + X1) / 2, 288, f"distance {it('r')} from the Earth's centre (1000 km)", INK, "middle"))
out.append(text(318, 20, f"speed {it('v')} (km/s)"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
