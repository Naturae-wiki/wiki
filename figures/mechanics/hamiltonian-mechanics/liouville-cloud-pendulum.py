"""A cloud of pendulums in phase space, without and with friction (units m = g = length = 1).

The outline of a disc of initial states is carried by dq/dt = p, dp/dt = -sin q - gamma p with a
fourth-order Runge-Kutta step. Left, gamma = 0: the cloud shears but its area is constant.
Right, gamma = 0.3: the area falls as exp(-gamma t).
Used by content/mechanics/hamiltonian-mechanics/liouvilles-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, exp, hypot, pi, sin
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


LABELS = {
    (0.0, 0): (210, 60, "start"),
    (0.0, 2): (210, 250, "start"),
    (0.0, 4): (20, 300, "start"),
    (0.0, 6.4): (20, 60, "start"),
    (0.3, 0): (540, 60, "start"),
    (0.3, 2): (540, 250, "start"),
    (0.3, 4): (350, 300, "start"),
    (0.3, 6.4): (350, 60, "start"),
}


def label(gamma, t, value, color):
    x, y, anchor = LABELS[gamma, t]
    text(x, y, f'{it("t")} = {t:g}, area {value:.2f}', color, anchor)


N, RADIUS, CENTRE = 72, 0.45, (0.0, 1.35)
TIMES = (0, 2, 4, 6.4)
COLORS = (INK, BLUE, GREEN, RED)
DASHES = ("", "6 3", "2 3", "")


def step(q, p, gamma, h):
    def rate(q, p):
        return p, -sin(q) - gamma * p
    a = rate(q, p)
    b = rate(q + h / 2 * a[0], p + h / 2 * a[1])
    c = rate(q + h / 2 * b[0], p + h / 2 * b[1])
    d = rate(q + h * c[0], p + h * c[1])
    return (q + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]),
            p + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]))


def flow(points, gamma, t, h=0.01):
    for _ in range(round(t / h)):
        points = [step(q, p, gamma, h) for q, p in points]
    return points


def area(points):
    return abs(sum(a * d - c * b for (a, b), (c, d) in zip(points, points[1:] + points[:1]))) / 2


def disc(n):
    return [(CENTRE[0] + RADIUS * cos(2 * pi * i / n), CENTRE[1] + RADIUS * sin(2 * pi * i / n))
            for i in range(n)]


for cx, gamma, title in ((165, 0.0, "no friction: area constant"),
                         (497, 0.3, "friction: area shrinks")):
    cy, u = 172, 62

    def pix(z):
        return cx + u * z[0], cy - u * z[1]

    arrow(cx - 155, cy, cx + 157, cy, width=1)
    arrow(cx, 315, cx, 30, width=1)
    text(cx, 16, title, anchor="middle", extra=' font-weight="bold"')
    text(cx + 155, cy + 16, it("q"), anchor="end")
    text(cx - 7, 42, it("p"), anchor="end")
    for t, color, dash in zip(TIMES, COLORS, DASHES):
        cloud = flow(disc(N), gamma, t)
        line([pix(z) for z in cloud], color, 1.6, dash, color, True, 0.22)
        exact = area(flow(disc(720), gamma, t))
        dot(*pix(flow([CENTRE], gamma, t)[0]), color, 2.5)
        label(gamma, t, exact, color)
        print(gamma, t, "area", round(exact, 4), "ratio", round(exact / area(disc(720)), 4),
              "exp", round(exp(-gamma * t), 4), "centre", flow([CENTRE], gamma, t)[0])

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
