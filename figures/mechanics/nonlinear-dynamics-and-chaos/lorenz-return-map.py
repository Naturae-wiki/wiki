"""Order inside the chaos of the Lorenz system (sigma = 10, beta = 8/3, rho = 28).

Left: z(t) with its successive maxima marked. Right: each maximum plotted against the one before;
the points fall on a thin tent-shaped curve that is steeper than 45 degrees everywhere.
Used by content/mechanics/nonlinear-dynamics-and-chaos/lorenz-system.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/lorenz-return-map.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


class Panel:
    """Plot area: maps data to pixels and draws the frame, ticks and labels."""

    def __init__(self, left, right, top, bottom, xlim, ylim):
        self.box = left, right, top, bottom
        self.xlim, self.ylim = xlim, ylim

    def x(self, v):
        a, b = self.xlim
        return self.box[0] + (v - a) / (b - a) * (self.box[1] - self.box[0])

    def y(self, v):
        a, b = self.ylim
        return self.box[3] - (v - a) / (b - a) * (self.box[3] - self.box[2])

    def frame(self, xticks, yticks):
        l, r, t, b = self.box
        d = "".join(f"M{self.x(v):.1f} {b}v4" for v, _ in xticks)
        d += "".join(f"M{l} {self.y(v):.1f}h-4" for v, _ in yticks)
        out.append(f'<path d="M{l} {t}V{b}H{r}V{t}Z{d}" fill="none" stroke="{INK}"/>')
        for v, s in xticks:
            text(self.x(v), b + 17, s, "middle")
        for v, s in yticks:
            text(l - 7, self.y(v) + 4, s, "end")

    def line(self, pts, color, width=1.6, dash=""):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        s = " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in pts)
        out.append(f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')

    def dots(self, pts, color, size=1.5):
        """Many small dots, as one path with relative moves on a half-pixel grid."""
        grid = sorted({(round(2 * self.x(a)), round(2 * self.y(b))) for a, b in pts})
        d, px, py = "", 0, 0
        for a, b in grid:
            d += f"m{a - px} {b - py}h0"
            px, py = a, b
        out.append(f'<path transform="scale(.5)" d="{d}" fill="none" stroke="{color}" '
                   f'stroke-width="{2 * size}" stroke-linecap="round"/>')


def text(x, y, s, anchor="start", color=INK, size=None, rotate=False):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    c = f' fill="{color}"' if color != INK else ""
    f = f' font-size="{size}"' if size else ""
    p = f'transform="translate({x:.1f} {y:.1f}) rotate(-90)"' if rotate else f'x="{x:.1f}" y="{y:.1f}"'
    out.append(f'<text {p}{a}{c}{f}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def num(v):
    return f"{v:g}".replace("-", "−")


def ticks(*vals):
    return [(v, num(v)) for v in vals]


def rk4(f, u, t, dt):
    """One Runge-Kutta step for du/dt = f(t, u)."""
    k1 = f(t, u)
    k2 = f(t + dt / 2, [a + dt / 2 * b for a, b in zip(u, k1)])
    k3 = f(t + dt / 2, [a + dt / 2 * b for a, b in zip(u, k2)])
    k4 = f(t + dt, [a + dt * b for a, b in zip(u, k3)])
    return [a + dt / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(u, k1, k2, k3, k4)]


DT = 0.005


def lorenz(t, u):
    x, y, z = u
    return [10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z]


u, z = [1.0, 1.0, 1.0], []
for n in range(100000):
    u = rk4(lorenz, u, 0, DT)
    if n >= 4000:                        # drop the transient
        z.append(u[2])
peaks = []                               # (time, height) of every maximum, by a parabola through 3 points
for n in range(1, len(z) - 1):
    a, b, c = z[n - 1:n + 2]
    if b > a and b >= c:
        peaks.append((n * DT, b + (a - c) ** 2 / (8 * (2 * b - a - c))))
heights = [h for _, h in peaks]

START = 30                               # first maximum shown on the left
t0 = peaks[START][0] - 0.4
i0 = round(t0 / DT)
p = Panel(46, 344, 36, 262, (0, 8), (0, 52))
p.frame(ticks(0, 2, 4, 6, 8), ticks(0, 10, 20, 30, 40, 50))
p.line([(8 * k / 320, z[i0 + 5 * k]) for k in range(321)], BLUE, 1.4)
shown = [q for q in peaks[START:] if q[0] - t0 < 7.6]
for n, (t, h) in enumerate(shown, 1):
    out.append(f'<circle cx="{p.x(t - t0):.1f}" cy="{p.y(h):.1f}" r="3.2" fill="{RED}"/>')
    text(p.x(t - t0), p.y(h) - 7, str(n), "middle", RED, 11)
text(46, 26, f'{it("z")} against time, maxima numbered')
text(195, 298, f'time {it("t")}', "middle")
text(14, 149, it("z"), "middle", rotate=True)

m = Panel(416, 648, 36, 262, (30, 48), (30, 48))
m.frame(ticks(30, 35, 40, 45), ticks(30, 35, 40, 45))
m.line([(30, 30), (48, 48)], INK, 1, "5 4")
m.dots(list(zip(heights, heights[1:])), BLUE, 1.7)
path = f"M{m.x(shown[0][1]):.1f} {m.y(shown[1][1]):.1f}"
for (_, b), (_, c) in zip(shown[1:4], shown[2:5]):
    path += f"H{m.x(b):.1f}V{m.y(c):.1f}"
out.append(f'<path d="{path}" fill="none" stroke="{RED}" stroke-width="1.3"/>')
for n in range(4):
    a, b = m.x(shown[n][1]), m.y(shown[n + 1][1])
    out.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3.2" fill="{RED}"/>')
    dx, dy, anchor = ((-5, 14, "end"), (-7, -3, "end"), (-7, -3, "end"), (7, 0, "start"))[n]
    text(a + dx, b + dy, f"{n + 1}→{n + 2}", anchor, RED, 11)
text(416, 26, "each maximum against the one before")
text(532, 298, "this maximum", "middle")
text(376, 149, "next maximum", "middle", rotate=True)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
