"""Curved streamlines and vorticity are different things.

Three plane flows, each with the path of a small four-armed float drawn at equal time intervals.
The centre of the float follows the fluid; its arms turn at half the local vorticity (integrated
numerically). Solid rotation: omega = 2 Omega. Shear flow v = k y: omega = -k. Free vortex
v = Gamma / (2 pi r): omega = 0, so the float goes round without turning.
Used by content/fluid-dynamics/ideal-fluids/vorticity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/ideal-fluids/vorticity-floats.py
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
R = 68.0                    # radius of the orbit drawn, pixels
CY = 150


def solid(x, y):
    return -y, x


def free(x, y):
    r2 = x * x + y * y
    return -y / r2, x / r2


def shear(x, y):
    return y, 0.0


def curl(f, x, y, h=1e-5):
    """Vorticity of the plane flow f by central differences."""
    return (f(x + h, y)[1] - f(x - h, y)[1] - f(x, y + h)[0] + f(x, y - h)[0]) / (2 * h)


def track(f, x, y, t_end, shots, n=1200):
    """Position and orientation of a float at `shots` equal time intervals (midpoint rule)."""
    out, a, dt = [(x, y, 0.0)], 0.0, t_end / n
    for i in range(1, n + 1):
        u, v = f(x, y)
        xm, ym = x + u * dt / 2, y + v * dt / 2
        u, v = f(xm, ym)
        a += 0.5 * curl(f, xm, ym) * dt
        x, y = x + u * dt, y + v * dt
        if i % (n // shots) == 0:
            out.append((x, y, a))
    return out


def floats(cx, states, scale):
    """Draw the float at each state; the arm with a dot shows how it has turned."""
    s = []
    for x, y, a in states:
        px, py = cx + scale * x, CY - scale * y
        c, d = 13 * cos(a), 13 * sin(a)
        s.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="15" fill="#fff" fill-opacity="0.75"/>')
        s.append(line([(px - c, py + d), (px + c, py - d)], INK, 2.2) + line([(px - d, py - c), (px + d, py + c)], INK, 2.2))
        s.append(f'<circle cx="{px + c:.1f}" cy="{py - d:.1f}" r="4" fill="{RED}"/>')
    return s


out = []
C = (110, 330, 550)
for cx, name, sub in ((C[0], "Solid rotation", "vorticity 2Ω: turns"), (C[1], "Shear flow", "vorticity −k: turns"),
                      (C[2], "Free vortex", "vorticity 0: does not turn")):
    out.append(text(cx, 20, name) + text(cx, 285, sub, RED))
for cx, power in ((C[0], 1), (C[2], -1)):   # velocity arrows on a diagonal, speed proportional to r**power
    out.append(f'<circle cx="{cx}" cy="{CY}" r="{R}" fill="none" stroke="{BLUE}" stroke-width="1.4"/>')
    out.append(f'<circle cx="{cx}" cy="{CY}" r="2.5" fill="{BLUE}"/>')
    for r in (0.42, 0.74, 1.42):
        x, y = cx + R * r * cos(pi / 4), CY - R * r * cos(pi / 4)
        d = 0.5 * cos(pi / 4) * (22 * r if power > 0 else 18 / r)
        out.append(arrow(x + d, y + d, x - d, y - d, BLUE, 1.8))
for i in range(-3, 4):      # shear flow
    y = CY - 27 * i
    if i not in (0, 2):     # the floats occupy row 2
        out.append(arrow(C[1], y, C[1] + 25 * i, y, BLUE, 1.8))
out.append(line([(C[1], CY - 95), (C[1], CY + 95)], BLUE, 1, "3 3"))
out += floats(C[0], track(solid, 0, -1, 1.5 * pi, 3), R)
out += floats(C[2], track(free, 0, -1, 1.5 * pi, 3), R)
out += floats(C[1], track(shear, -1.0, 0.8, 2.5, 3), R)
write(out)
