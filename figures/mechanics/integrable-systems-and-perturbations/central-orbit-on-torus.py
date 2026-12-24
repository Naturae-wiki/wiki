"""Orbits in V = -k/r - s/r^2 (units m = k = L = 1) and the same orbits on the flat torus of angles.

With K = sqrt(1 - 2 s), the orbit is r = p / (1 + e cos(K phi)), p = K^2, and the frequencies of the
two angles satisfy omega_phi / omega_r = 1/K. K = 2/3 gives a closed orbit, K = sqrt(5) - 1.5 = 0.736...
one that never closes.
Used by content/mechanics/integrable-systems-and-perturbations/integrable-systems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import asin, cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 262
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, opacity=1):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    extra = (f' stroke-dasharray="{dash}"' if dash else "") + (
        f' fill-opacity="{opacity}"' if opacity != 1 else "")
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5, dash=""):
    """Straight arrow in pixels, head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    line([(x0, y0), (x1 - 7 * ux, y1 - 7 * uy)], color, width, dash)
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}Z" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


ECC = 0.55
CASES = ((82, 244, 2 / 3, 2, BLUE, "ratio 3/2: closes"),
         (416, 578, sqrt(5) - 1.5, 7, RED, "ratio 1.359\u2026: never closes"))
CY, HALF = 135, 66


def radius(phi, k):
    return k * k / (1 + ECC * cos(k * phi))


for cx, tx, k, turns, color, title in CASES:
    r_max, r_min = k * k / (1 - ECC), k * k / (1 + ECC)
    u = 70 / r_max
    print("K", k, "ratio", 1 / k, "s", (1 - k * k) / 2, "r", r_min, r_max)
    # orbit in the plane; `turns` is the number of radial oscillations drawn
    total = 2 * pi * turns / k
    n = 48 * turns
    for r in (r_min, r_max):
        out.append(f'<circle cx="{cx}" cy="{CY}" r="{r * u:.1f}" fill="none" stroke="{INK}" '
                   'stroke-dasharray="1 3"/>')
    line([(cx + u * radius(total * i / n, k) * cos(total * i / n),
           CY - u * radius(total * i / n, k) * sin(total * i / n)) for i in range(n + 1)], color, 1.5)
    dot(cx, CY, INK, 3)
    # flat torus: straight line of slope 1/K, cut at the edges
    line([(tx - HALF, CY - HALF), (tx + HALF, CY - HALF), (tx + HALF, CY + HALF), (tx - HALF, CY + HALF)],
         INK, 1.2, close=True)
    d, x, y, moved = [], 0.0, 0.0, 0.0
    while moved < turns - 1e-9:
        go = min(1 - x, (1 - y) * k, turns - moved)
        x2, y2 = x + go, y + go / k
        d.append(f"M{tx - HALF + 2 * HALF * x:.1f} {CY + HALF - 2 * HALF * y:.1f}"
                 f"L{tx - HALF + 2 * HALF * x2:.1f} {CY + HALF - 2 * HALF * y2:.1f}")
        moved += go
        x, y = (0.0 if x2 > 1 - 1e-9 else x2), (0.0 if y2 > 1 - 1e-9 else y2)
    out.append(f'<path d="{"".join(d)}" fill="none" stroke="{color}" stroke-width="1.5"/>')
    text((cx + tx) / 2, 20, title, color, "middle", ' font-weight="bold"')
    text(cx, 44, "orbit in the plane", anchor="middle")
    text(tx, 44, "on the torus", anchor="middle")
    text(tx, CY + HALF + 32, f'radial angle {it("\u03b8")}₁', anchor="middle")
    text(tx - HALF - 5, CY + 4, f'{it("\u03b8")}₂', anchor="end")
    text(tx - HALF, CY + HALF + 15, "0", anchor="middle")
    text(tx + HALF, CY + HALF + 15, "2\u03c0", anchor="middle")
    text(tx - HALF - 6, CY - HALF + 5, "2\u03c0", anchor="end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
