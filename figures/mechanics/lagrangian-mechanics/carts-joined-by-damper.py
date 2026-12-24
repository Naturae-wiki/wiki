"""Two carts joined by a damper. Left: the setup. Right: velocities of the two carts and of the centre
of mass, and below the kinetic energy left, falling at the rate 2F.
Used by content/mechanics/lagrangian-mechanics/rayleigh-dissipation-function.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/carts-joined-by-damper.py
"""
from math import exp, hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 340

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


M1, M2, BD, U = 1.0, 3.0, 1.5, 2.0       # masses (kg), damping (kg/s), first cart's speed (m/s)
MU, V = M1 * M2 / (M1 + M2), M1 * U / (M1 + M2)
G = BD / MU                              # decay rate of the relative velocity, 1/s


def cart(x, w, label, mass):
    path(f"M{x} 150h{w}v-46h{-w}z", INK, 1.8, fill="#efe9dd")
    for c in (x + 14, x + w - 14):
        dot(c, 157, INK, 7, "#fff")
    text(x + w / 2, 124, label)
    text(x + w / 2, 141, mass)


path("M12 165H318", INK, 2)
cart(24, 76, f"{it('m')}{sub('1')}", "1 kg")
cart(214, 92, f"{it('m')}{sub('2')}", "3 kg")
# dashpot: cylinder fixed to the left cart, piston to the right one
path("M100 128H132M170 114H132V142H170M156 118V138M156 128H214", BLUE, 2.2)
text(157, 104, f"damper {it('b')}", BLUE)
arrow(38, 92, 92, 92, RED, 2.2)
text(65, 83, f"{it('v')}{sub('1')}", RED)
arrow(240, 92, 268, 92, GREEN, 2.2)
text(254, 83, f"{it('v')}{sub('2')}", GREEN)
text(165, 200, f"force on cart 1: −{it('b')}({it('v')}{sub('1')} − {it('v')}{sub('2')})", RED)
text(165, 222, f"force on cart 2: +{it('b')}({it('v')}{sub('1')} − {it('v')}{sub('2')})", GREEN)
text(165, 250, f"both from {it('F')} = ½ {it('b')}({it('v')}{sub('1')} − {it('v')}{sub('2')})²", BLUE)

ts = [i / 15 for i in range(31)]
ax = Axes((400, 160, 565, 22), (0, 2), (0, 2), (0, 0.5, 1, 1.5, 2), (0, 1, 2), "",
          "velocity (m/s)")
ax.line([0, 2], lambda t: V, INK, 1, ' stroke-dasharray="2 3"')
ax.line(ts, lambda t: V + M2 / (M1 + M2) * U * exp(-G * t), RED, 2.2)
ax.line(ts, lambda t: V - M1 / (M1 + M2) * U * exp(-G * t), GREEN, 2.2, ' stroke-dasharray="7 4"')
text(452, 72, f"cart 1", RED, "start")
text(470, 153, "cart 2", GREEN, "start")
text(571, ax(0, V)[1] + 4, "centre of mass", anchor="start")
KF = 0.5 * (M1 + M2) * V * V


def kin(t):
    return KF + 0.5 * MU * U * U * exp(-2 * G * t)


ay = Axes((400, 295, 565, 205), (0, 2), (0, 2), (0, 0.5, 1, 1.5, 2), (0, 1, 2), "time (s)",
          "energy (J)")
top = [ay(t, kin(t)) for t in ts]
x0, y0 = ay(0, KF)
path(curve(top) + f"V{y0:.1f}H{x0:.1f}Z", "none", 0, ' fill-opacity="0.18"', OCHRE)
ay.line([0, 2], lambda t: KF, INK, 1, ' stroke-dasharray="2 3"')
path(curve(top), OCHRE, 2.2)
text(452, 232, f"slope −2{it('F')}", OCHRE, "start")
text(571, y0 + 4, "0.5 J remains", anchor="start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
