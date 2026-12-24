"""Ideal flow past a cylinder, without and with circulation.

Left and middle: streamlines, traced numerically from equally spaced values of psi, for the
potential flow U (r + a^2/r) cos(theta) and for the same flow plus a clockwise circulation
Gamma = 2 pi a U. Dots mark the stagnation points. Right: pressure coefficient
(p - p_inf) / (rho U^2 / 2) = 1 - (v/U)^2 on the surface without circulation, from the front stagnation point.
Used by content/fluid-dynamics/ideal-fluids/potential-flow.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/ideal-fluids/cylinder-potential-flow.py
"""
from math import *
from pathlib import Path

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


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    head = [(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")


W, H = 660, 300
A = 32.0                    # radius of the cylinder, pixels
CY = 140
XM, YMAX = 3.05, 3.2        # half width and half height of the flow panels, in radii


def psi(x, y, g):
    """Stream function with U = a = 1; g = Gamma / (2 pi a U), clockwise circulation."""
    r2 = x * x + y * y
    return y * (1 - 1 / r2) + g * log(sqrt(r2))


def solve(x, c, g, lo, hi):
    """y in [lo, hi] with psi = c, by bisection (psi increases with y there)."""
    for _ in range(45):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if psi(x, m, g) < c else (lo, m)
    return (lo + hi) / 2


def flow(cx, g):
    s = []
    for c in [0.25 + 0.5 * k for k in range(-9, 11)]:
        # trace from the left edge by following the velocity with small midpoint steps
        x = -XM
        y = None
        n = 400
        ys = [-YMAX - 2 + (2 * YMAX + 4) * i / n for i in range(n + 1)]
        for y0, y1 in zip(ys, ys[1:]):
            if (psi(x, y0, g) - c) * (psi(x, y1, g) - c) <= 0:
                y = solve(x, c, g, y0, y1)
                break
        if y is None:
            continue
        pts, h = [(x, y)], 0.02
        while x < XM and len(pts) < 900:
            u, v = vel(x, y, g)
            q = hypot(u, v)
            u, v = vel(x + h * u / q / 2, y + h * v / q / 2, g)
            q = hypot(u, v)
            x, y = x + h * u / q, y + h * v / q
            pts.append((x, y))
        run = [(cx + A * p, CY - A * q) for p, q in pts[:-1:14] + pts[-1:]]
        if max(abs(q) for _, q in pts) <= YMAX:
            s.append(line(run, BLUE, 1.4))
    s.append(f'<circle cx="{cx}" cy="{CY}" r="{A}" fill="{OCHRE}" fill-opacity="0.35" stroke="{INK}" stroke-width="1.5"/>')
    b = asin(g / 2)         # stagnation points at theta = -b and pi + b
    for t in (-b, pi + b):
        s.append(f'<circle cx="{cx + A * cos(t):.1f}" cy="{CY - A * sin(t):.1f}" r="4" fill="{RED}"/>')
    return s


def vel(x, y, g):
    r2 = x * x + y * y
    return 1 - (x * x - y * y) / r2 ** 2 + g * y / r2, -2 * x * y / r2 ** 2 - g * x / r2


out = [text(108, 20, "No circulation"), text(318, 20, "With circulation"), text(550, 20, "Pressure, no circulation")]
out += flow(108, 0.0) + flow(318, 1.0)
out.append(arrow(318, CY + 8, 318, CY - 22, RED, 3))
out.append(text(108, 275, "drag 0, lift 0") + text(318, 275, "drag 0, lift upwards", RED))

X0, X1, T, B = 474, 640, 45, 235


def q(deg, c):
    return X0 + (X1 - X0) * deg / 180, T + (B - T) * (1.0 - c) / 4.4


out.append(line([(X0, T), (X0, B), (X1, B)], INK, 1.2) + line([q(0, 0), q(180, 0)], INK, 1, "3 3"))
out.append(line([q(3 * i, 1 - 4 * sin(radians(3 * i)) ** 2) for i in range(61)], BLUE, 2.4))
for d in (0, 90, 180):
    x, _ = q(d, 0)
    out.append(line([(x, B), (x, B + 4)], INK, 1.2) + text(x, B + 18, f"{d}°"))
for c in (1, 0, -1, -2, -3):
    _, y = q(0, c)
    out.append(line([(X0 - 4, y), (X0, y)], INK, 1.2) + text(X0 - 8, y + 5, str(c).replace("-", "−"), anchor="end"))
out.append(text(557, 275, "angle from the front"))
out.append('<text transform="translate(440 140) rotate(-90)" text-anchor="middle" font-size="13">(p − p∞) / (ρU²/2)</text>')
write(out)
