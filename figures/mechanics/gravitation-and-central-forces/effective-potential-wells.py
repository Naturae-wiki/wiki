"""Effective potential of an attractive inverse-square force, in units r0 = L^2/(mu k) and k/r0:
U_eff = -1/r + 1/(2 r^2). Left: the two terms, their sum and three energies. Right: the orbit of
the middle energy (eccentricity 0.6) between its two turning radii.
Used by content/mechanics/gravitation-and-central-forces/effective-potential.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/effective-potential-wells.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310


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

X0, X1, Y0, Y1 = 48, 372, 270, 34     # left plot
R_MAX, U_MIN, U_MAX = 5.0, -1.1, 0.9
ECC = 0.6
E_BOUND = -(1 - ECC ** 2) / 2          # -0.32
E_FREE = 0.2
R_IN, R_OUT = 1 / (1 + ECC), 1 / (1 - ECC)


def px(r):
    return X0 + r / R_MAX * (X1 - X0)


def py(u):
    return Y0 - (u - U_MIN) / (U_MAX - U_MIN) * (Y0 - Y1)


def curve(f, r_start):
    """Points of f(r) from r_start on, denser near the centre."""
    rs = [r_start + (R_MAX - r_start) * (i / 45) ** 2 for i in range(46)]
    return [(px(r), py(f(r))) for r in rs]


def root(c):
    """Innermost r with U_eff(r) = c, for c > 0: from c r^2 + r - 1/2 = 0."""
    return (-1 + (1 + 2 * c) ** 0.5) / (2 * c)


out.append(line([(X0, Y1), (X0, Y0), (X1, Y0)], INK, 1) + line([(X0, py(0)), (X1, py(0))], INK, 0.7))
for r in range(6):
    out.append(line([(px(r), Y0), (px(r), Y0 + 4)], INK, 1) + text(px(r), Y0 + 17, r, INK, "middle"))
for u in (-1, -0.5, 0, 0.5):
    label = f"{u:g}".replace("-", "−")
    out.append(line([(X0 - 4, py(u)), (X0, py(u))], INK, 1) + text(X0 - 7, py(u) + 4, label, INK, "end"))
out.append(line(curve(lambda r: 1 / (2 * r * r), (0.5 / U_MAX) ** 0.5), OCHRE, 1.6, "7 4"))
out.append(line(curve(lambda r: -1 / r, 1 / -U_MIN), BLUE, 1.6, "2 3"))
out.append(line(curve(lambda r: -1 / r + 1 / (2 * r * r), root(U_MAX)), INK, 2.4))
# energies
out.append(line([(px(R_IN), py(E_BOUND)), (px(R_OUT), py(E_BOUND))], RED, 1.8))
for r in (R_IN, R_OUT):
    out.append(dot(px(r), py(E_BOUND), 3.5, RED))
    out.append(line([(px(r), py(E_BOUND)), (px(r), Y0)], RED, 0.8, "3 3"))
out.append(dot(px(1), py(-0.5), 4, GREEN))
out.append(line([(px(root(E_FREE)), py(E_FREE)), (X1, py(E_FREE))], GREEN, 1.8, "10 3 2 3"))
out.append(dot(px(root(E_FREE)), py(E_FREE), 3.5, GREEN))
# labels
out.append(text(px(1.02), py(0.58), f"centrifugal term {it('L')}²/(2{it('μr')}²)", OCHRE))
out.append(text(px(1.32), py(-0.98), f"{it('U')} = −{it('k')}/{it('r')}", BLUE))
out.append(text(px(3.55), py(-0.38), f"{it('U')}{sub('eff')}", INK))
out.append(text(px(2.5), py(0.25), "unbound", GREEN) + text(px(1.42), py(-0.29), "bound", RED))
out.append(text(px(1.0), py(-0.63), "circle", GREEN, "middle"))
out.append(text(px(R_IN) - 3, Y0 - 5, f"{it('r')}{sub('min')}", RED, "end") + text(px(R_OUT) + 4, Y0 - 5, f"{it('r')}{sub('max')}", RED))
out.append(text((X0 + X1) / 2, 304, f"distance {it('r')} / {it('r')}{sub('0')}", INK, "middle"))
out.append(text(8, 20, f"energy / ({it('k')}/{it('r')}{sub('0')})"))
# --- Right: orbit ---
CX, CY, S = 530, 152, 45
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S * R_OUT:.1f}" fill="none" stroke="{RED}" stroke-dasharray="3 3"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S * R_IN:.1f}" fill="none" stroke="{RED}" stroke-dasharray="3 3"/>')
pts = []
for i in range(60):
    th = 2 * pi * i / 60
    r = 1 / (1 + ECC * cos(th))
    pts.append((CX + S * r * cos(th), CY - S * r * sin(th)))
out.append(line(pts, INK, 2.2, "", "none", True) + dot(CX, CY, 3.5))
out.append(dot(CX + S * R_IN, CY, 3.5, RED) + dot(CX - S * R_OUT, CY, 3.5, RED))
out.append(line([(CX, CY), (CX + S * R_OUT * cos(1.05), CY - S * R_OUT * sin(1.05))], RED, 0.9))
out.append(text(CX + 47, CY - 58, f"{it('r')}{sub('max')}", RED))
out.append(line([(CX + S * R_IN * cos(-0.9), CY - S * R_IN * sin(-0.9)), (CX + 44, CY + 50)], RED, 0.9))
out.append(text(CX + 46, CY + 60, f"{it('r')}{sub('min')}", RED))
out.append(text(CX, 20, "the bound orbit in the plane", INK, "middle"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
