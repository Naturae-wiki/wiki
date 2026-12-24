"""Two pucks joined by a spring on a smooth table, from a numerical solution. Left: paths of the
pucks and of the centre of mass. Right: angular momentum of each puck and of the pair, on a level
table and on one tilted by 3 degrees.
Used by content/mechanics/lagrangian-mechanics/symmetries-and-conservation-laws.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/two-pucks-on-a-spring.py
"""
from math import hypot, radians, sin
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


M1, M2, K, REST = 1.0, 2.0, 12.0, 0.50   # masses (kg), stiffness (N/m), natural length (m)
START = (0.0, 0.0, 0.8, 0.0, 0.0, 1.2, 0.3, -0.3)   # x1 y1 x2 y2 and velocities
DT, STEPS = 0.001, 2400


def rate(s, gx):
    x1, y1, x2, y2, a, b, c, d = s
    r = hypot(x2 - x1, y2 - y1)
    f = K * (r - REST) / r
    fx, fy = f * (x2 - x1), f * (y2 - y1)
    return (a, b, c, d, fx / M1 + gx, fy / M1, -fx / M2 + gx, -fy / M2)


def solve(gx):
    """Fourth-order Runge-Kutta; gx is the acceleration of gravity along the table."""
    s, res = START, [START]
    for _ in range(STEPS):
        k1 = rate(s, gx)
        k2 = rate([a + DT / 2 * b for a, b in zip(s, k1)], gx)
        k3 = rate([a + DT / 2 * b for a, b in zip(s, k2)], gx)
        k4 = rate([a + DT * b for a, b in zip(s, k3)], gx)
        s = [a + DT / 6 * (p + 2 * q + 2 * r + u) for a, p, q, r, u in zip(s, k1, k2, k3, k4)]
        res.append(s)
    return res


def spin(s):
    """Angular momenta about the origin of the two pucks."""
    x1, y1, x2, y2, a, b, c, d = s
    return M1 * (x1 * b - y1 * a), M2 * (x2 * d - y2 * c)


level, tilted = solve(0.0), solve(9.81 * sin(radians(3)))
ax = Axes((58, 280, 328, 46), (-0.1, 1.4), (-0.35, 0.95), (0, 0.5, 1), (0, 0.5),
          f"{it('x')} (m)", f"{it('y')} (m)")
for i in range(0, STEPS + 1, 400):
    x1, y1, x2, y2 = level[i][:4]
    path(curve([ax(x1, y1), ax(x2, y2)]), INK, 0.8, ' stroke-dasharray="2 3"')
path(curve([ax(*s[:2]) for s in level[::50]]), RED, 2)
path(curve([ax(*s[2:4]) for s in level[::50]]), BLUE, 2)
cm = [((M1 * s[0] + M2 * s[2]) / 3, (M1 * s[1] + M2 * s[3]) / 3) for s in level]
path(curve([ax(*cm[0]), ax(*cm[-1])]), GREEN, 2.2, ' stroke-dasharray="7 4"')
for i in range(0, STEPS + 1, 400):
    dot(*ax(*level[i][:2]), RED, 4)
    x, y = ax(*level[i][2:4])
    path(f"M{x - 4:.1f} {y - 4:.1f}h8v8h-8z", BLUE, 1, fill=BLUE)
    x, y = ax(*cm[i])
    path(f"M{x:.1f} {y - 5:.1f}l5 9h-10z", GREEN, 1, fill=GREEN)
for x, c, t in ((58, RED, "● 1 kg"), (120, BLUE, "■ 2 kg"), (182, GREEN, "▲ centre of mass")):
    text(x, 24, t, c, "start")

bx = Axes((410, 280, 575, 46), (0, 2.4), (-2, 1), (0, 1, 2), (-2, -1, 0, 1), "time (s)",
          "angular momentum (kg m²/s)")
ts = range(0, STEPS + 1, 60)
for k, c, d in ((0, RED, ""), (1, BLUE, ' stroke-dasharray="8 3"')):
    path(curve([bx(i * DT, spin(level[i])[k]) for i in ts]), c, 1.8, d)
path(curve([bx(0, sum(spin(level[0]))), bx(2.4, sum(spin(level[-1])))]), INK, 3)
path(curve([bx(i * DT, sum(spin(tilted[i]))) for i in ts]), OCHRE, 2, ' stroke-dasharray="2 3"')
ends = ((spin(level[-1])[0], RED, "1 kg"), (spin(level[-1])[1], BLUE, "2 kg"),
        (sum(spin(level[-1])), INK, "total"), (sum(spin(tilted[-1])), OCHRE, "total, tilted"))
for v, c, t in ends:
    text(581, bx(0, v)[1] + {"2 kg": -2, "total, tilted": 10}.get(t, 4), t, c, "start")
if __name__ == "__main__":
    for i in (0, 500, 1000):
        s = level[i]
        r = hypot(s[2] - s[0], s[3] - s[1])
        kin = (M1 * (s[4] ** 2 + s[5] ** 2) + M2 * (s[6] ** 2 + s[7] ** 2)) / 2
        print(i * DT, [round(v, 3) for v in s], "r", round(r, 3), "Px", round(M1 * s[4] + M2 * s[6], 4),
              "Py", round(M1 * s[5] + M2 * s[7], 4), "J", [round(v, 3) for v in spin(s)],
              "T", round(kin, 3), "V", round(K / 2 * (r - REST) ** 2, 3), "J tilted", round(sum(spin(tilted[i])), 3))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
