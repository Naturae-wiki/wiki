"""Kelvin's and Helmholtz's theorems in pictures.

Left: a loop of marked fluid is carried by a Rankine vortex (solid rotation inside a core, free
vortex outside). Its shape changes, its circulation, integrated numerically along the computed
loop, does not. Right: a piece of vortex tube is stretched to four times its length; its section
becomes four times smaller and its vorticity four times larger.
Used by content/fluid-dynamics/ideal-fluids/kelvin-and-helmholtz-theorems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 300
XC, RL = 1.0, 0.85          # centre and radius of the loop at the start; core radius = 1


def velocity(x, y):
    """Rankine vortex with unit angular velocity in the core."""
    w = min(1.0, 1 / (x * x + y * y))
    return -w * y, w * x


def carried(x, y, t):
    """Position at time t of the parcel that starts at (x, y): it turns at a constant rate."""
    a = t * min(1.0, 1 / (x * x + y * y))
    return x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)


def loop(t, n):
    return [carried(XC + RL * cos(2 * pi * i / n), RL * sin(2 * pi * i / n), t) for i in range(n)]


def circulation(pts):
    """Integral of v . dl along a closed polygon, midpoint rule."""
    total = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        u, v = velocity((x0 + x1) / 2, (y0 + y1) / 2)
        total += u * (x1 - x0) + v * (y1 - y0)
    return total


def text(x, y, s, color=INK, anchor="middle", size=13):
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def arrow(x0, y0, x1, y1, color, width=2, s=9):
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    a, b = x1 - s * ux, y1 - s * uy
    return (f'<path d="M{x0:.1f} {y0:.1f}L{a:.1f} {b:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<polygon points="{x1:.1f},{y1:.1f} {a - .4 * s * uy:.1f},{b + .4 * s * ux:.1f} '
            f'{a + .4 * s * uy:.1f},{b - .4 * s * ux:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none" stroke-linejoin="round">']
out.append(text(215, 20, "A loop of fluid carried by a vortex"))
S = 38
g0 = circulation(loop(0, 4000))
for xc, t, name in ((62, 0, "start"), (208, 2 * pi / 3, "1/3 turn of the core"),
                    (362, 2 * pi, "1 turn")):
    yc = 138
    out.append(f'<circle cx="{xc}" cy="{yc}" r="{S}" fill="{INK}" fill-opacity=".13" '
               f'stroke="{INK}" stroke-dasharray="3 3"/>')
    pts = " ".join(f"{xc + S * x:.1f},{yc - S * y:.1f}" for x, y in loop(t, 90 + int(40 * t)))
    out.append(f'<polygon points="{pts}" stroke="{RED}" stroke-width="2.2"/>')
    out.append(text(xc + (8 if t == 0 else 0), 246, name))
    out.append(text(xc + (8 if t == 0 else 0), 266, f"Γ/Γ₀ = {circulation(loop(t, 4000)) / g0:.2f}", RED))
out.append(arrow(62 - 20, 138, 62 - 20, 162, INK, 1.5, 7))

# --- Right: a vortex tube before and after stretching ---
out.append(f'<path d="M456 12V288" stroke="{INK}" stroke-opacity=".3"/>')
out.append(text(560, 20, "Stretching a vortex tube"))


def tube(x, y0, length, r, n):
    """Upright tube with n vortex lines and its bottom at pixel row y0."""
    e, top = r * .3, y0 - length
    s = [f'<path d="M{x - r} {top}V{y0}A{r} {e:.1f} 0 0 0 {x + r} {y0}V{top}" fill="{BLUE}" '
         f'fill-opacity=".12" stroke="{BLUE}" stroke-width="2"/>',
         f'<ellipse cx="{x}" cy="{top}" rx="{r}" ry="{e:.1f}" stroke="{BLUE}" stroke-width="2"/>']
    for i in range(n):
        u = x + r * (2 * i / (n - 1) - 1) * .62
        s.append(arrow(u, y0 - 2, u, top - 20, RED, 1.4, 7))
    return "".join(s)


out.append(tube(518, 236, 45, 32, 3))
out.append(tube(612, 236, 180, 16, 3))
out.append(text(518, 266, "length ℓ") + text(612, 266, "length 4ℓ"))
out.append(text(518, 286, "vorticity ω", RED) + text(612, 286, "4ω", RED))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
