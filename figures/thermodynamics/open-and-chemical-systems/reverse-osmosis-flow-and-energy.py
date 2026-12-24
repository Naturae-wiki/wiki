"""Osmosis, reverse osmosis and the least work of desalination, for sea water of osmotic pressure 27 bar.

Left: flow of water through the membrane, proportional to applied pressure minus osmotic pressure.
Right: osmotic pressure of the remaining brine, 27 bar/(1 - R), against the fraction R of water
recovered; the shaded area up to R = 0.5 is the least work per volume of feed.
Used by content/thermodynamics/open-and-chemical-systems/osmotic-pressure.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/open-and-chemical-systems/reverse-osmosis-flow-and-energy.py
"""
from math import hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310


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


PI0 = 27.0  # bar

P = Plot(56, 306, 252, 34, (0, 80), (-30, 60))
P.area([(0, 0), (0, -PI0), (PI0, 0)], BLUE, 0.2)
P.area([(PI0, 0), (80, 0), (80, 80 - PI0)], OCHRE, 0.25)
P.line([(0, 0), (80, 0)], INK, "", 1)
P.line([(0, -PI0), (80, 80 - PI0)], INK)
P.dot(PI0, 0, RED)
P.text(PI0, 0, "equilibrium: 27 bar", RED, dx=10, dy=17)
P.text(20, -20, "osmosis: water", BLUE)
P.text(20, -20, "enters the solution", BLUE, dy=15)
P.text(4, 48, "reverse osmosis: water")
P.text(4, 48, "leaves the solution", dy=15)
P.axes(same(range(0, 81, 20)), [(0, "0")], "applied pressure difference (bar)", "water flow out of solution", "Direction of flow", 28)

Q = Plot(390, 640, 252, 34, (0, 0.8), (0, 140))
curve = [(x, PI0 / (1 - x)) for x in grid(0, 0.8, 32)]
Q.area([(0, 0)] + [c for c in curve if c[0] < 0.501] + [(0.5, 0)], OCHRE, 0.25)
Q.line(curve, INK)
Q.line([(0, 54), (0.5, 54), (0.5, 0)], RED, "7 4", 1.5)
Q.dot(0.5, 54, RED)
Q.dot(0, PI0)
Q.text(0.02, 54, "constant 54 bar", RED, dy=-7)
Q.text(0.25, 13, "least work", anchor="middle")
Q.text(0.02, PI0, "27", dy=-6, dx=3)
Q.text(0.44, 104, "brine", anchor="end", dx=30)
Q.axes(same((0, 0.2, 0.4, 0.6, 0.8)), same(range(0, 141, 20)), "fraction of water recovered", "osmotic pressure (bar)",
       "Concentrating the brine")

body = "\n".join(P.out + Q.out)
Path(__file__).with_suffix(".svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">\n{body}\n</svg>\n',
    encoding="utf-8")
