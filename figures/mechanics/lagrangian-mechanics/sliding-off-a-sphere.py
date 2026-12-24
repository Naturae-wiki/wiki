"""A puck sliding from rest at the top of a smooth sphere. Left: the normal force, to scale, at a few
angles until it vanishes. Right: the multiplier divided by the weight against the angle.
Used by content/mechanics/lagrangian-mechanics/constraint-forces-and-lagrange-multipliers.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/sliding-off-a-sphere.py
"""
from math import acos, cos, degrees, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript, returning to the baseline afterwards."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra="", fill="none"):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points):
    """SVG path data through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def dot(x, y, color=INK, r=4.0, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2.0, size=8.0, extra=""):
    """Straight arrow with a filled head."""
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    bx, by, h = x1 - size * ux, y1 - size * uy, size * 0.42
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
    out.append(f'<polygon points="{x1:.1f},{y1:.1f} {bx - h * uy:.1f},{by + h * ux:.1f} '
               f'{bx + h * uy:.1f},{by - h * ux:.1f}" fill="{color}"/>')


class Axes:
    """Rectangular plot area with ticks; call it on data to get pixels."""

    def __init__(self, box, xr, yr, xt, yt, xl, yl):
        self.box, self.xr, self.yr = box, xr, yr
        x0, y0, x1, y1 = box
        path(f"M{x0} {y1}V{y0}H{x1}")
        for t in xt:
            px = self(t, yr[0])[0]
            path(f"M{px:.1f} {y0}v4")
            text(px, y0 + 17, f"{t:g}".replace("-", "−"))
        for t in yt:
            py = self(xr[0], t)[1]
            path(f"M{x0} {py:.1f}h-4")
            text(x0 - 7, py + 4, f"{t:g}".replace("-", "−"), anchor="end")
        text((x0 + x1) / 2, y0 + 36, xl)
        text(0, 0, yl, extra=f' transform="translate({x0 - 38} {(y0 + y1) / 2:.0f}) rotate(-90)"')

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        return (x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (x1 - x0),
                y0 + (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (y1 - y0))

    def line(self, xs, f, color, width=2.0, extra=""):
        path(curve([self(x, f(x)) for x in xs]), color, width, extra)

    def level(self, y, extra=' stroke-dasharray="2 3"'):
        a, b = self(self.xr[0], y), self(self.xr[1], y)
        path(f"M{a[0]:.1f} {a[1]:.1f}H{b[0]:.1f}", INK, 0.8, extra)


END = acos(2 / 3)            # angle at which the multiplier vanishes


def lam(t):
    """Multiplier over weight for a start from rest at the top."""
    return 3 * cos(t) - 2


R, XC, YC = 165, 70, 278
path(f"M{XC - 45} {YC - (R * R - 45 * 45) ** .5:.1f}A{R} {R} 0 0 1 {XC + R} {YC}", INK, 2)
path(f"M{XC} {YC}V{YC - R}", INK, 0.8, ' stroke-dasharray="3 3"')
path(f"M{XC} {YC}L{XC + R * sin(END):.1f} {YC - R * cos(END):.1f}", INK, 0.8, ' stroke-dasharray="3 3"')
path(f"M{XC} {YC - 50}A50 50 0 0 1 {XC + 50 * sin(END):.1f} {YC - 50 * cos(END):.1f}")
text(XC + 26, YC - 56, "48.2°")
text(XC + 74, YC - 50, it("R"))
for d in (0, 15, 30, 40):
    t = radians(d)
    x, y = XC + R * sin(t), YC - R * cos(t)
    n = 62 * lam(t)
    arrow(x, y, x + n * sin(t), y - n * cos(t), RED, 2.2, 7)
    dot(x, y, INK, 4)
# free flight after leaving: parabola tangent to the sphere, lengths in units of R
c, s = 2 / 3, (5 / 9) ** 0.5
v2 = c                       # v^2 = g R cos(theta)
pts = []
for i in range(11):
    x = s + i * 0.045
    u = x - s
    pts.append((XC + R * x, YC - R * (c - u * s / c - u * u / (2 * v2 * c * c))))
path(curve(pts), BLUE, 2, ' stroke-dasharray="6 4"')
dot(XC + R * s, YC - R * c, BLUE, 5, "#fff")
text(XC + R * s + 10, YC - R * c - 4, "leaves the sphere", BLUE, "start")
text(XC + 12, YC - R - 58, f"normal force {it('N')} = {it('λ')}", RED, "start")
text(XC + R + 42, YC + 4, "free fall", BLUE, "start")

ax = Axes((410, 255, 640, 40), (0, 90), (-2, 1.5), (0, 15, 30, 45, 60, 75, 90), (-2, -1, 0, 1),
          f"angle from the top {it('θ')} (degrees)", f"multiplier / weight, {it('λ')} / {it('mg')}")
ax.level(0, "")
de = degrees(END)
ax.line([de * i / 20 for i in range(21)], lambda d: lam(radians(d)), RED, 2.4)
ax.line([de + (90 - de) * i / 16 for i in range(17)], lambda d: lam(radians(d)), INK, 1.6,
        ' stroke-dasharray="5 4"')
dot(*ax(de, 0), BLUE, 5, "#fff")
x, y = ax(de, 0)
text(x + 8, y - 9, "contact lost, 48.2°", BLUE, "start")
x, y = ax(30, lam(radians(30)))
dot(x, y, RED)
text(x + 8, y - 6, "0.60 at 30°", RED, "start")
text(448, 205, "the sphere would", INK, "start")
text(448, 220, "have to pull", INK, "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
