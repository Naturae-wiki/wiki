"""Hamilton-Jacobi fronts and trajectories for projectiles (m = 1 kg, g = 9.81 m/s^2).

All projectiles have energy E = 12.5 J (zero of height at the launch level) and horizontal momentum
3 kg m/s. Dashed: level lines of W = a x - (2mE - a^2 - 2 m^2 g y)^(3/2) / (3 m^2 g), the
characteristic function on the rising branch. Solid: rising trajectories, which cross them at right angles.
Used by content/mechanics/hamiltonian-mechanics/hamilton-jacobi-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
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


M, G, ALPHA, E = 1.0, 9.81, 3.0, 12.5
C = 2 * M * E - ALPHA ** 2                  # p_y squared at y = 0
TOP = C / (2 * M * M * G)                   # turning height
U, X0, Y0 = 268, 60, 270                    # pixels per metre, pixel position of the origin


def px(x, y):
    return X0 + U * x, Y0 - U * y


def py(y):
    return sqrt(max(C - 2 * M * M * G * y, 0))


def level(w, y):
    """x at height y on the line W = w."""
    return (w + py(y) ** 3 / (3 * M * M * G)) / ALPHA


def clip(points):
    return [px(x, y) for x, y in points if 0 <= x <= 2.0]


heights = [TOP * (1 - (1 - i / 24) ** 2) for i in range(25)]   # denser near the top
line([px(0, TOP), px(2.0, TOP)], INK, 1, "1 3")
for k in range(-2, 7):
    pts = clip([(level(k, y), y) for y in heights])
    if len(pts) > 1:
        line(pts, BLUE, 1.6, "6 4")
        if level(k, 0) <= 2:
            text(pts[0][0] + 5, Y0 + 16, f"{k}".replace("-", "\u2212"), BLUE, "middle")
text(X0 + U * 2.03, Y0 + 16, f'{it("W")} (J s)', BLUE)
for x0 in (-0.9, -0.6, -0.3, 0.0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8):
    pts = clip([(x0 + ALPHA / M * (4 - py(y)) / G, y) for y in heights])
    if len(pts) > 1:
        line(pts, RED, 2.6 if x0 == 0 else 1.3)

# one state on the thick trajectory: p = grad W
t = 0.2
x, y = 3 * t, 4 * t - G * t * t / 2
a, b = px(x, y)
dot(a, b, INK, 4)
s = 40
arrow(a, b, a + s * ALPHA, b - s * py(y), INK, 2.4)
text(a + s * ALPHA + 8, b - s * py(y) + 6, f'{it("p")} = \u2207{it("W")}', INK, "start",
     ' font-weight="bold" stroke="#fff" stroke-width="4" paint-order="stroke"')

arrow(X0, Y0, X0 + U * 2.0 + 14, Y0, width=1)
arrow(X0, Y0, X0, 26, width=1)
for h in (0, 0.2, 0.4, 0.6, 0.8):
    line([(X0 - 4, Y0 - U * h), (X0, Y0 - U * h)], INK, 1)
    text(X0 - 8, Y0 - U * h + 4, f"{h:g}", anchor="end")
text(X0 + 8, 32, f'height {it("y")} (m)')
text(X0 + U * 2 + 8, Y0 - U * TOP + 4, "top")
text(X0 + U * 2 + 18, Y0 + 1, it("x"))
line([(X0, 312), (X0 + 34, 312)], RED, 2)
text(X0 + 42, 316, "trajectories (rising part)")
line([(X0 + 260, 312), (X0 + 294, 312)], BLUE, 1.6, "6 4")
text(X0 + 302, 316, f'fronts {it("W")} = constant')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
