"""Left: grounded sphere of radius R with a charge q at distance 3R from the centre; the image -q/3
sits at R/3, and every point of the sphere is three times closer to the image than to the charge.
Right: heat released near a wall; an image of opposite sign keeps the wall at zero, an equal image
makes it insulating. The part of each curve behind the wall is fictitious.
Used by content/differential-equations/greens-functions/method-of-images.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/greens-functions/image-sources-sphere-and-wall.py
"""
from math import cos, exp, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 270


def text(x, y, s, color=INK, anchor="start", size=12):
    """A label; *x* in the string is set in italics."""
    parts = s.replace("-", "−").split("*")
    s = "".join(f'<tspan font-style="italic">{p}</tspan>' if i % 2 else p
                for i, p in enumerate(parts))
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.0, dash=""):
    """A polyline through pixel points."""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def dot(x, y, color=INK, hollow=False):
    fill = "white" if hollow else color
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{fill}" stroke="{color}" stroke-width="1.5"/>'


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """A straight arrow from (x0, y0) to (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    tip = f"{x1:.1f},{y1:.1f} {bx - 3.5 * uy:.1f},{by + 3.5 * ux:.1f} {bx + 3.5 * uy:.1f},{by - 3.5 * ux:.1f}"
    return line([(x0, y0), (bx, by)], color, width) + f'<polygon points="{tip}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

# --- Left: the sphere, in units of R ---
S, CX, CY = 76, 92, 140                     # pixels per R, centre of the sphere
a = 3.0
b, q_image = 1 / a, -1 / a
sx, sy = lambda x: CX + S * x, lambda y: CY - S * y
P = (cos(radians(45)), sin(radians(45)))
d, d_image = hypot(P[0] - a, P[1]), hypot(P[0] - b, P[1])
assert abs(d / d_image - a) < 1e-12        # the ratio of distances is a/R on the whole sphere
out.append(text(170, 16, "Sphere: a smaller image, inside", anchor="middle", size=13))
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S}" fill="{INK}" fill-opacity="0.07" stroke="{INK}" stroke-width="2"/>')
out.append(line([(sx(0), sy(0)), (sx(a), sy(0))], INK, 1, "2 4"))
out.append(line([(sx(P[0]), sy(P[1])), (sx(a), sy(0))], RED, 1.5))
out.append(line([(sx(P[0]), sy(P[1])), (sx(b), sy(0))], BLUE, 1.5, "5 3"))
out.append(dot(sx(P[0]), sy(P[1])))
out.append(text(sx(P[0]) + 8, sy(P[1]) - 6, "P, where *φ* = 0"))
out.append(dot(sx(a), sy(0), RED))
out.append(text(sx(a), sy(0) - 12, "*q*", RED, "middle", 14))
out.append(dot(sx(b), sy(0), BLUE, True))
out.append(text(sx(b), sy(0) + 19, "-*q*/3", BLUE, "middle"))
out.append(line([(sx(0) - 3, sy(0)), (sx(0) + 3, sy(0))], INK, 2))
mid = ((P[0] + a) / 2, P[1] / 2)
out.append(text(sx(mid[0]) + 8, sy(mid[1]) - 8, "*d*", RED))
out.append(text(sx(0.44), sy(0.42), "*d*/3", BLUE, "end"))
for x, row, label in ((b, 240, "*R*/3"), (a, 256, "3*R*")):
    out.append(line([(sx(0), row), (sx(x), row)]))
    out.append(line([(sx(0), row - 4), (sx(0), row + 4)]) + line([(sx(x), row - 4), (sx(x), row + 4)]))
    if x == a:
        out.append(text(sx(a / 2), row - 5, label, anchor="middle"))
    else:
        out.append(text(sx(x) + 7, row + 4, label))

# --- Right: heat kernel released at distance 1 from the wall, width sigma = 1 ---
X0, Y0 = 500, 218
px, py = lambda x: X0 + 42 * x, lambda u: Y0 - 300 * u
K = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
out.append(text(X0 + 5, 16, "Wall: the sign sets the condition", anchor="middle", size=13))
out.append(f'<rect x="{px(-3.4):.1f}" y="30" width="{3.4 * 42:.1f}" height="{Y0 + 32 - 30}" fill="{INK}" fill-opacity="0.07"/>')
out.append(line([(px(0), 30), (px(0), Y0 + 32)], INK, 2))
out.append(line([(px(-3.4), Y0), (px(3.4), Y0)]))
for sign, color in ((1, RED), (-1, BLUE)):
    f = lambda x: K(x - 1) + sign * K(x + 1)
    lo = -3.4 if sign > 0 else -0.33       # stop the negative part at the bottom of the panel
    behind = [lo + (0 - lo) * i / 24 for i in range(25)]
    front = [3.4 * i / 30 for i in range(31)]
    out.append(line([(px(x), py(f(x))) for x in behind], color, 1.6, "4 4"))
    out.append(line([(px(x), py(f(x))) for x in front], color, 2.4))
    out.append(dot(px(0), py(f(0)), color, sign < 0))
out.append(text(px(0.2), 44, "image +: flat at", RED))
out.append(text(px(0.2), 59, "an insulated wall", RED))
for i, s in enumerate(("image -:", "zero at", "the wall")):
    out.append(text(px(1.3), py(0.15) + 15 * i, s, BLUE, "middle"))
out.append(text(px(-3.3), 44, "behind the wall:", size=11))
out.append(text(px(-3.3), 58, "fictitious", size=11))
for x in (-1, 1):
    out.append(line([(px(x), Y0), (px(x), Y0 + 5)]))
out.append(text(px(1), Y0 + 19, "source, *d*", anchor="middle"))
out.append(text(px(-1.2), Y0 + 19, "image, -*d*", anchor="middle"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
