"""A particle of 2 kg starting at (1 m, 0) with velocity (0, 1.2 m/s) in two potentials:
V = k (x^2 + y^2) / 2 with k = 8 N/m, which is unchanged by rotations, and
V = (kx x^2 + ky y^2) / 2 with kx = 8 and ky = 18 N/m, which is not. Contours of V and orbits on
the left; the angular momentum about the origin against time on the right. Exact solutions.
Used by content/mechanics/lagrangian-mechanics/noethers-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/symmetry-and-angular-momentum.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, size=12):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
            f'font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.5, dash=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def arrow(x1, y1, x2, y2, color=INK, width=2, dash=""):
    """Straight arrow with a filled head at (x2, y2)."""
    n = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    head = (f"{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} "
            f"{bx + 4 * uy:.1f},{by - 4 * ux:.1f}")
    return line([(x1, y1), (bx, by)], color, width, dash) + f'<polygon points="{head}" fill="{color}"/>'


def dot(x, y, r=4, color=INK, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


def write(parts, w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *parts, "</svg>"]) + "\n",
                                                  encoding="utf-8")


M, KX, V0 = 2.0, 8.0, 1.2
CASES = [(8.0, BLUE, "", 95, "rotational symmetry"), (18.0, RED, "7 4", 285, "no rotational symmetry")]


def state(t, ky):
    """Position and velocity at time t."""
    wx, wy = sqrt(KX / M), sqrt(ky / M)
    return cos(wx * t), V0 / wy * sin(wy * t), -wx * sin(wx * t), V0 * cos(wy * t)


def angular_momentum(t, ky):
    x, y, vx, vy = state(t, ky)
    return M * (x * vy - y * vx)


out = []
S, YC = 62, 135                         # pixels per metre, centre row of the contour panels
for ky, color, dash, xc, title in CASES:
    out.append(text(xc, 22, title, "middle", size=13))
    for v in (1, 2.5, 4.5, 7):          # contour V = v joules
        out.append(f'<ellipse cx="{xc}" cy="{YC}" rx="{S * sqrt(2 * v / KX):.1f}" '
                   f'ry="{S * sqrt(2 * v / ky):.1f}" fill="none" stroke="#b5aea6"/>')
    pts = [state(i * pi / 60, ky)[:2] for i in range(61 if ky == KX else 121)]
    out.append(line([(xc + S * x, YC - S * y) for x, y in pts], color, 2.2, dash))
    out.append(dot(xc, YC, 2.5) + dot(xc + S, YC, 5, color))
    out.append(arrow(xc + S, YC, xc + S, YC - 34, INK, 1.8))
out.append(text(190, 250, f'grey: curves of equal {it("V")};  dot and arrow: start', "middle"))

X0, X1, YZ, SL = 440, 640, 140, 34      # right plot; YZ row of zero, SL pixels per kg m2/s


def tp(t):
    return X0 + t / 3.2 * (X1 - X0)


def lp(v):
    return YZ - v * SL


out.append(text((X0 + X1) / 2, 22, "Angular momentum", "middle", size=13))
out.append(line([(X0, 45), (X0, 225)], INK, 1) + line([(X0, YZ), (X1, YZ)], INK, 1))
for v in (-2, -1, 0, 1, 2):
    out.append(line([(X0 - 4, lp(v)), (X0, lp(v))], INK, 1)
               + text(X0 - 8, lp(v) + 4, str(v).replace("-", "−"), "end"))
for t in (1, 2, 3):
    out.append(line([(tp(t), YZ - 3), (tp(t), YZ + 3)], INK, 1) + text(tp(t), 250, t, "middle"))
out.append(text(X0 + 4, 250, "time (s)"))
out.append(f'<text transform="translate(406 135) rotate(-90)" text-anchor="middle" font-size="12" '
           f'fill="{INK}">angular momentum (kg m²/s)</text>')
for ky, color, dash, *_ in CASES:
    vals = [(i * 0.05, angular_momentum(i * 0.05, ky)) for i in range(65)]
    out.append(line([(tp(t), lp(v)) for t, v in vals], color, 2.5, dash))
    print("ky", ky, "L from", round(min(v for _, v in vals), 3), "to", round(max(v for _, v in vals), 3))
out.append(text(X1, lp(2.4) + 18, "conserved", "end", BLUE))
write(out, 660, 265)
