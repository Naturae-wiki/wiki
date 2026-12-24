"""A proton released from rest in crossed electric and magnetic fields. Left: its path, a cycloid.
Right: the mechanical momentum along y, the term qA_y and their constant sum against time.
Used by content/mechanics/lagrangian-mechanics/velocity-dependent-potentials.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/crossed-fields-momentum.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320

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


Q, M = 1.602176634e-19, 1.67262192e-27   # proton charge (C) and mass (kg)
E, B = 1000.0, 0.10                      # fields, V/m and T
OM = Q * B / M                           # cyclotron angular frequency, rad/s
A = E / (B * OM) * 1e3                   # radius of the cycloid, mm
T = 2 * pi / OM * 1e6                    # period, microseconds


def pos(f):
    """Position in mm after f periods."""
    a = 2 * pi * f
    return A * (1 - cos(a)), -A * (a - sin(a))


# --- left: x to the right, y upwards; the drift is towards negative y ---
S = 17.5                                 # pixels per mm
X0, Y0 = 105, 44


def px(p):
    return X0 + S * p[0] * 1.0, Y0 - S * p[1]


path(f"M{X0} {Y0}V{Y0 + 13.6 * S:.1f}", INK, 1)
arrow(X0, Y0, X0 + 90, Y0, INK, 1, 7)
arrow(X0, Y0, X0, Y0 - 32, INK, 1, 7)
text(X0 + 98, Y0 + 4, it("x"))
text(X0 - 10, Y0 - 24, it("y"))
xm = X0 + 2 * A * S
path(f"M{xm:.1f} {Y0 + 4}V{Y0 + 13.6 * S:.1f}", INK, 0.8, ' stroke-dasharray="3 3"')
path(curve([px(pos(i / 32)) for i in range(65)]), BLUE, 2.2)
for i in range(17):
    dot(*px(pos(i / 8)), BLUE, 2.4)
for k in (1, 2):
    yy = Y0 + k * 2 * pi * A * S
    path(f"M{X0 - 4} {yy:.1f}h8")
    text(X0 - 9, yy + 4, f"{-2 * pi * A * k:.2f} mm".replace("-", "−"), anchor="end")
text(X0 - 9, Y0 + 12, "start", anchor="end")
text(xm + 5, Y0 + 13.6 * S, f"{it('x')} = {2 * A:.2f} mm", anchor="start")
arrow(205, 120, 262, 120, RED, 2.4)
text(233, 111, it("E"), RED)
dot(212, 165, GREEN, 8, "#fff")
dot(212, 165, GREEN, 2)
text(228, 169, f"{it('B')} out of the page", GREEN, "start")
arrow(212, 195, 212, 245, BLUE, 2)
text(223, 224, f"drift {it('E')} / {it('B')}", BLUE, "start")

ax = Axes((425, 268, 640, 40), (0, 2), (-4, 4), (0, 0.5, 1, 1.5, 2), (-4, -2, 0, 2, 4),
          "time (periods of 0.656 µs)", "momentum (10⁻²³ kg m/s)")
K = M * E / B * 1e23
fs = [i / 24 for i in range(49)]
ax.line(fs, lambda f: K * (1 - cos(2 * pi * f)), GREEN, 2, ' stroke-dasharray="7 4"')
ax.line(fs, lambda f: -K * (1 - cos(2 * pi * f)), BLUE, 2)
ax.line([0, 2], lambda f: 0, RED, 3)
text(ax(1, 0)[0], 52, f"{it('qA')}{sub('y')} = {it('qBx')}", GREEN)
text(ax(1, 0)[0], 258, f"{it('m')} d{it('y')}/d{it('t')}", BLUE)
text(ax(0.5, 0)[0], ax(0, 0.35)[1], f"{it('p')}{sub('y')} = 0", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
