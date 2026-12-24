"""The worked example of the page, f(x, y, z) = x²y + z, in the plane z = 0, where f = x²y.

Level curves x²y = c (c = 1, 2, 4, 8, 16) with short arrows along the gradient direction
(all drawn with the same length). At the point (1, 2) the gradient is (4, 1, 1); its part in
the plane, (4, 1), is drawn to scale and is perpendicular to the level curve x²y = 2 there.
The dashed green arrow is its projection on the unit vector n = (1, 1)/√2: the directional
derivative 5/√2 ≈ 3.54, smaller than the in-plane length √17 ≈ 4.12.
Used by content/geometry/vector-and-tensor-calculus/gradient.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/gradient-level-curves.py
"""
from math import atan2, cos, hypot, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
GREY = "#9a948e"
W, H = 640, 330
S = 85                         # pixels per unit
OX, OY = 50, 305               # pixel position of (0, 0)
XMAX, YMAX = 3.0, 3.2
LEVELS = [1, 2, 4, 8, 16]
DASHES = ["2 3", "", "6 3", "8 3 2 3", "4 2"]
X0, Y0 = 1.0, 2.0              # the point of the worked example
K = 0.22                       # drawing scale for the gradient: units of length per unit of |grad f|


def f(x, y, z=0.0):
    return x * x * y + z


def grad(x, y, z=0.0):
    return (2 * x * y, x * x, 1.0)


def P(x, y):
    return round(OX + S * x), round(OY - S * y)


def arrow(p, q, color, width=2.5, dash="", head=11):
    ang = atan2(q[1] - p[1], q[0] - p[0])
    hw = head * 0.42
    bx, by = q[0] - head * cos(ang), q[1] - head * sin(ang)
    h1 = (round(bx + hw * sin(ang)), round(by - hw * cos(ang)))
    h2 = (round(bx - hw * sin(ang)), round(by + hw * cos(ang)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{p[0]} {p[1]}L{round(bx)} {round(by)}" stroke="{color}" '
            f'stroke-width="{width}"{d}/>'
            f'<polygon points="{q[0]},{q[1]} {h1[0]},{h1[1]} {h2[0]},{h2[1]}" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start", size=12, italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}"{st}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


g = grad(X0, Y0)
g_full = sqrt(sum(c * c for c in g))
g_plane = hypot(g[0], g[1])
n = (1 / sqrt(2), 1 / sqrt(2))
d_n = g[0] * n[0] + g[1] * n[1]
tangent = (1.0, -2 * f(X0, Y0) / X0 ** 3)          # slope of y = c / x² at x = X0
assert abs(g[0] * tangent[0] + g[1] * tangent[1]) < 1e-12
assert abs(g_full - sqrt(18)) < 1e-12 and abs(d_n - 5 / sqrt(2)) < 1e-12

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']
out.append(f'<clipPath id="plot"><rect x="{OX}" y="{P(0, YMAX)[1]}" width="{round(S * XMAX)}" '
           f'height="{round(S * YMAX)}"/></clipPath>')
# axes and ticks
o, xe, ye = P(0, 0), P(XMAX, 0), P(0, YMAX)
ticks = "".join(f"M{P(i, 0)[0]} {o[1]}v5" for i in range(1, 4))
ticks += "".join(f"M{o[0]} {P(0, j)[1]}h-5" for j in range(1, 4))
out.append(f'<path d="M{xe[0]} {o[1]}H{o[0]}V{ye[1]}{ticks}" stroke="{INK}" fill="none"/>')
for i in range(0, 4):
    out.append(text(P(i, 0)[0], o[1] + 18, str(i), anchor="middle"))
for j in range(1, 4):
    out.append(text(o[0] - 9, P(0, j)[1] + 4, str(j), anchor="end"))
out.append(text(xe[0] + 4, o[1] + 4, "x", italic=True))
out.append(text(o[0] - 4, ye[1] - 8, "y", anchor="middle", italic=True))

# level curves y = c / x²
out.append('<g clip-path="url(#plot)" fill="none">')
for c, dash in zip(LEVELS, DASHES):
    xa = sqrt(c / YMAX)
    pts = " ".join("%d,%d" % P(xa + (XMAX - xa) * t / 40, c / (xa + (XMAX - xa) * t / 40) ** 2)
                   for t in range(41))
    width = 2 if c == f(X0, Y0) else 1.3
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="{width}"{d}/>')
out.append("</g>")
for c in LEVELS:
    xl = sqrt(c / (YMAX - 0.12))
    ql = P(xl, YMAX - 0.12)
    out.append(text(ql[0] + 6, ql[1] + 4, f"{c:g}", BLUE, size=11))

# field of gradient directions, all the same length
L = 0.17
for i in range(1, 6):
    for j in range(1, 6):
        x, y = 0.5 * i, 0.5 * j
        if hypot(x - X0, y - Y0) < 0.6:
            continue
        gx, gy, _ = grad(x, y)
        m = hypot(gx, gy)
        out.append(arrow(P(x, y), P(x + L * gx / m, y + L * gy / m), GREY, 1.2, head=6))

# the worked example at (1, 2)
p0 = P(X0, Y0)
t = (tangent[0] / hypot(*tangent), tangent[1] / hypot(*tangent))
ta, tb = P(X0 - 0.35 * t[0], Y0 - 0.35 * t[1]), P(X0 + 0.35 * t[0], Y0 + 0.35 * t[1])
out.append(f'<path d="M{ta[0]} {ta[1]}L{tb[0]} {tb[1]}" stroke="{INK}" stroke-width="1" '
           f'stroke-dasharray="1 3"/>')
gu = (g[0] / g_plane, g[1] / g_plane)
r = 0.1
c1 = P(X0 + r * gu[0], Y0 + r * gu[1])
c2 = P(X0 + r * gu[0] + r * t[0], Y0 + r * gu[1] + r * t[1])
c3 = P(X0 + r * t[0], Y0 + r * t[1])
out.append(f'<path d="M{c1[0]} {c1[1]}L{c2[0]} {c2[1]}L{c3[0]} {c3[1]}" fill="none" '
           f'stroke="{INK}" stroke-width="1"/>')
g_tip = P(X0 + K * g[0], Y0 + K * g[1])
pr_tip = P(X0 + K * d_n * n[0], Y0 + K * d_n * n[1])
out.append(f'<path d="M{g_tip[0]} {g_tip[1]}L{pr_tip[0]} {pr_tip[1]}" stroke="{GREY}" '
           f'stroke-dasharray="2 2"/>')
out.append(arrow(p0, pr_tip, GREEN, 2.5, "6 3"))
out.append(arrow(p0, g_tip, RED, 3))
out.append(f'<circle cx="{p0[0]}" cy="{p0[1]}" r="4" fill="{INK}"/>')
out.append(text(p0[0] - 8, p0[1] + 16, "(1, 2)", anchor="end"))
out.append(text(g_tip[0] + 6, g_tip[1] + 4, f"∇{it('f')}", RED))
out.append(text(pr_tip[0] - 50, pr_tip[1] - 2, f"{it('n')}·∇{it('f')}", GREEN))

# side notes with the computed numbers
x0, y0 = 345, 30
notes = [
    (INK, f"{it('f')} = {it('x')}²{it('y')} + {it('z')}, plane {it('z')} = 0"),
    (RED, f"∇{it('f')}(1, 2, 0) = ({g[0]:g}, {g[1]:g}, {g[2]:g}),  |∇{it('f')}| = √18 ≈ {g_full:.2f}"),
    (RED, f"drawn: the in-plane part ({g[0]:g}, {g[1]:g}), length {g_plane:.2f}"),
    (INK, "perpendicular to the level curve through (1, 2)"),
    (GREEN, f"along {it('n')} = (1, 1)/√2:  rate {d_n:.2f} &lt; {g_full:.2f}"),
    (BLUE, f"blue: level curves {it('x')}²{it('y')} = {it('c')}, {it('c')} written at the top"),
    (GREY, "grey arrows: direction of ∇f only"),
]
for i, (col, s) in enumerate(notes):
    out.append(text(x0, y0 + 20 * i, s, col, size=12))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
