"""Virtual work in a scissor jack. Left: the jack in two neighbouring positions, with the virtual
displacements of the load and of one end of the screw. Right: force in the screw against the angle.
Used by content/mechanics/lagrangian-mechanics/virtual-work-principle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/scissor-jack.py
"""
from math import cos, hypot, radians, sin, tan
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


A = 105                      # side of the rhombus, pixels
XB, YB = 165, 262            # bottom joint
T1, T2 = radians(30), radians(42)


def joints(t):
    """Left, top and right joints of the rhombus at angle t."""
    c, s = A * cos(t), A * sin(t)
    return (XB - c, YB - s), (XB, YB - 2 * s), (XB + c, YB - s)


for t, dash, w in ((T2, ' stroke-dasharray="5 4"', 1.3), (T1, "", 3)):
    le, to, ri = joints(t)
    path(curve([(XB, YB), le, to, ri]) + "Z", INK, w, dash)
le, to, ri = joints(T1)
_, to2, ri2 = joints(T2)
path(f"M{le[0]:.1f} {le[1]:.1f}H{ri[0]:.1f}", BLUE, 4)
for p in ((XB, YB), le, to, ri):
    dot(*p, INK, 4, "#fff")
path(f"M{XB - 45} {YB + 6}h90", INK, 2)
# forces
arrow(XB, 44, XB, to2[1] - 7, RED, 2.4)
text(XB + 9, 62, f"load {it('W')}", RED, "start")
arrow(ri[0] + 60, ri[1], ri[0] + 8, ri[1], BLUE, 2.4)
text(ri[0] + 38, ri[1] - 9, it("F"), BLUE)
arrow(le[0] - 60, le[1], le[0] - 8, le[1], BLUE, 2.4)
text(le[0] - 38, le[1] - 9, it("F"), BLUE)
# virtual displacements
arrow(XB - 14, to[1], XB - 14, to2[1], GREEN, 2, 7)
text(XB - 22, to2[1] + 3, f"δ{it('y')}", GREEN, "end")
arrow(ri[0], ri[1] + 22, ri2[0], ri[1] + 22, GREEN, 2, 7)
path(f"M{ri[0]:.1f} {ri[1] + 8:.1f}v20", INK, 0.8)
text(ri[0] + 8, ri[1] + 26, f"δ{it('x')}", GREEN, "start")
path(f"M{XB + 42} {YB}A42 42 0 0 0 {XB + 42 * cos(T1):.1f} {YB - 42 * sin(T1):.1f}")
text(XB + 54, YB - 10, it("θ"))
text(XB, ri[1] + 17, "screw", BLUE)
text(XB - 68, YB - 14, it("a"))
text(165, 20, "Virtual step δθ at fixed time")

ax = Axes((400, 255, 640, 40), (10, 80), (0, 6), (10, 20, 30, 40, 50, 60, 70, 80), range(7),
          f"angle {it('θ')} (degrees)", f"screw force / load, {it('F')} / {it('W')}")
ax.level(1)
ax.line([10 + i for i in range(71)], lambda d: 1 / tan(radians(d)), BLUE, 2.2)
for d in (30, 60):
    x, y = ax(d, 1 / tan(radians(d)))
    dot(x, y, RED)
    dy = -8 if d == 30 else -21
    text(x + 8, y + dy, f"{1 / tan(radians(d)):.2f} at {d}°", RED, "start")
text(490, 70, f"{it('F')} = {it('W')} cot {it('θ')}", BLUE, "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
