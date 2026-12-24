"""A struck rod. Left: velocities just after the same blow at three points of a free rod. Right: the
impulse of a pivot at the end of the rod, relative to the blow, against the point struck.
Used by content/mechanics/rigid-body/angular-impulse.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/struck-rod-percussion.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330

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


TOP, LEN = 62, 200           # pixel row of the upper end and pixel length of the rod
U = 17                       # pixels per unit of J/M

for x0, b, c, name in ((62, 0, GREEN, "centre"), (152, 1 / 6, BLUE, "2/3 down"), (262, 1 / 2, RED, "end")):
    # y is measured from the centre in units of the length; v(y) = (J/M)(1 + 12 b y)
    path(f"M{x0 - 3} {TOP}h6v{LEN}h-6z", INK, 1.2, fill="#d9d2c4")
    for i in range(9):
        y = i / 8 - 0.5
        v = 1 + 12 * b * y
        py = TOP + (y + 0.5) * LEN
        if abs(v) > 0.05:
            arrow(x0, py, x0 + U * v, py, c, 1.6, min(6, abs(U * v) * 0.6))
    va, vb = 1 - 6 * b, 1 + 6 * b
    path(f"M{x0 + U * va:.1f} {TOP}L{x0 + U * vb:.1f} {TOP + LEN}", c, 1, ' stroke-dasharray="4 3"')
    yb = TOP + (b + 0.5) * LEN
    arrow(x0 - 40, yb, x0 - 5, yb, INK, 3.2, 9)
    text(x0 - 26, yb - 9, it("J"))
    if b:
        dot(x0, TOP + (0.5 - 1 / (12 * b)) * LEN, INK, 4.5, "#fff")
    text(x0, TOP + LEN + 24, name, c)
text(175, 24, "Free rod, just after the blow")
text(175, 308, "○ point at rest")

ax = Axes((420, 262, 640, 50), (0, 1), (-1, 0.75), (0, 0.25, 0.5, 0.75, 1), (-1, -0.5, 0, 0.5),
          f"distance of the blow from the pivot, {it('s')} / {it('ℓ')}",
          f"pivot impulse / blow, {it('J')}{sub('O')} / {it('J')}")
ax.level(0, "")
ax.line([0, 1], lambda s: 1.5 * s - 1, BLUE, 2.4)
for s, c in ((1 / 2, GREEN), (2 / 3, BLUE), (1, RED)):
    dot(*ax(s, 1.5 * s - 1), c, 4.5)
x, y = ax(2 / 3, 0)
text(x - 8, y - 22, "centre of", BLUE, "end")
text(x - 8, y - 8, "percussion", BLUE, "end")
text(ax(0.04, 0)[0], ax(0, -0.16)[1], "pivot pushes", INK, "start")
text(ax(0.04, 0)[0], ax(0, -0.16)[1] + 15, "back", INK, "start")
text(ax(0.97, 0)[0], ax(0, 0.64)[1], "pivot pushes forward", INK, "end")
text(530, 24, "Rod pivoted at its upper end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
