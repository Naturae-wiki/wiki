"""Brayton cycle of air (gamma = 1.4) between 300 K at the inlet and 1600 K at the turbine.

Left: efficiency, right: net work per kilogram of air, against pressure ratio. Solid: ideal.
Dashed: compressor and turbine each 88 % efficient.
Used by content/thermodynamics/second-law/stirling-and-brayton-cycles.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/brayton-efficiency-and-work.py
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300


class Plot:
    """One panel: maps data to pixels and collects SVG elements."""

    def __init__(self, x0, x1, y0, y1, xr, yr):
        self.box, self.xr, self.yr = (x0, x1, y0, y1), xr, yr  # y0 is the bottom pixel row
        self.out = [f'<path d="M{x0} {y1}V{y0}H{x1}" fill="none" stroke="{INK}"/>']

    def x(self, v):
        x0, x1, *_ = self.box
        return x0 + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * (x1 - x0)

    def y(self, v):
        *_, y0, y1 = self.box
        return y0 - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * (y0 - y1)

    def pts(self, data):
        return " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in data)

    def line(self, data, color=INK, dash="", width=2):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<polyline points="{self.pts(data)}" fill="none" stroke="{color}" '
                        f'stroke-width="{width}"{d}/>')

    def area(self, data, color, opacity=0.15):
        self.out.append(f'<polygon points="{self.pts(data)}" fill="{color}" fill-opacity="{opacity}"/>')

    def dot(self, a, b, color=INK):
        self.out.append(f'<circle cx="{self.x(a):.1f}" cy="{self.y(b):.1f}" r="4" fill="{color}"/>')

    def arrow(self, a, b, color=INK, dash=""):
        """Arrow from data point a to data point b."""
        x1, y1, x2, y2 = self.x(a[0]), self.y(a[1]), self.x(b[0]), self.y(b[1])
        n = hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / n, (y2 - y1) / n
        bx, by = x2 - 8 * ux, y2 - 8 * uy
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="1.5"{d}/>')
        self.out.append(f'<path d="M{x2:.1f} {y2:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
                        f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}z" fill="{color}"/>')

    def text(self, a, b, s, color=INK, anchor="start", dx=0, dy=0):
        self.out.append(f'<text x="{self.x(a) + dx:.1f}" y="{self.y(b) + dy:.1f}" fill="{color}" '
                        f'text-anchor="{anchor}">{s}</text>')

    def axes(self, xt, yt, xlabel, ylabel, title="", gap=36):
        """Ticks as (value, label) pairs, axis labels and a title."""
        x0, x1, y0, y1 = self.box
        for v, s in xt:
            self.out.append(f'<path d="M{self.x(v):.1f} {y0}v4" stroke="{INK}"/>')
            self.text(v, self.yr[0], s, anchor="middle", dy=17)
        for v, s in yt:
            self.out.append(f'<path d="M{x0} {self.y(v):.1f}h-4" stroke="{INK}"/>')
            self.text(self.xr[0], v, s, anchor="end", dx=-7, dy=4)
        self.out.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{y0 + 36}" text-anchor="middle">{xlabel}</text>')
        self.out.append(f'<text transform="translate({x0 - gap} {(y0 + y1) / 2:.0f}) rotate(-90)" '
                        f'text-anchor="middle">{ylabel}</text>')
        self.out.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{y1 - 12}" text-anchor="middle" '
                        f'font-weight="bold">{title}</text>')


def same(values):
    """Tick labels equal to the values."""
    return [(v, f"{v:g}".replace("-", "−")) for v in values]


def grid(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


T1, T3, CP, K = 300.0, 1600.0, 1.005, 0.4 / 1.4  # K, K, kJ/(kg K), (gamma - 1)/gamma


def cycle(rp, e):
    """Efficiency (%) and net work (kJ/kg) for component efficiency e."""
    a = rp**K
    turbine, compressor = e * T3 * (1 - 1 / a), T1 * (a - 1) / e
    return 100 * (turbine - compressor) / (T3 - T1 - compressor), CP * (turbine - compressor)


ratios = [1.01, 1.2, 1.5] + grid(2, 40, 38)
P = Plot(56, 316, 246, 34, (0, 40), (0, 70))
Q = Plot(396, 648, 246, 34, (0, 40), (0, 600))
for e, color, dash in ((1, INK, ""), (0.88, RED, "7 4")):
    data = [(r, *cycle(r, e)) for r in ratios]
    P.line([(r, n) for r, n, _ in data], color, dash)
    Q.line([(r, w) for r, _, w in data], color, dash)
    P.dot(20, cycle(20, e)[0], color)
    Q.dot(20, cycle(20, e)[1], color)
P.text(20, 57.5, "57.5 %", anchor="middle", dy=-9)
P.text(20, 41.5, "41.5 %", RED, anchor="middle", dy=18)
P.text(27, 55, "ideal")
P.text(24, 28, "losses included", RED)
Q.text(27, 545, "ideal")
Q.text(20, 225, "losses included", RED)
Q.axes(same(range(0, 41, 10)), same(range(0, 601, 200)), "pressure ratio", "net work (kJ per kg of air)", "Work")
P.axes(same(range(0, 41, 10)), same(range(0, 71, 10)), "pressure ratio", "efficiency (%)", "Efficiency")

body = "\n".join(P.out + Q.out)
Path(__file__).with_suffix(".svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">\n{body}\n</svg>\n',
    encoding="utf-8")
