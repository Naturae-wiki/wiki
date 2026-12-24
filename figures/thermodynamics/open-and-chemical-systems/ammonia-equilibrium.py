"""Equilibrium of N2 + 3 H2 = 2 NH3 from standard enthalpies, entropies and heat capacities at 298 K.

Left: log10 K against 1000/T, with constant enthalpy (dashed) and with constant heat capacities (solid).
Right: mole fraction of ammonia at equilibrium against pressure, from a 1:3 mixture of ideal gases,
using the solid curve for K.
Used by content/thermodynamics/open-and-chemical-systems/law-of-mass-action.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/open-and-chemical-systems/ammonia-equilibrium.py
"""
from math import exp, hypot, log, log10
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


R, T0 = 8.314462, 298.15
DH = -91.8e3                           # J/mol
DS = 2 * 192.8 - 191.6 - 3 * 130.7     # J/(mol K)
DC = 2 * 35.1 - 29.1 - 3 * 28.8        # J/(mol K)


def K(T, dc):
    h, s = DH + dc * (T - T0), DS + dc * log(T / T0)
    return exp(-h / (R * T) + s / R)


def fraction(k, p):
    """Mole fraction of NH3 at pressure p (bar), by bisection."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        x = (lo + hi) / 2
        q = x * x / ((1 - x) / 4 * (0.75 * (1 - x)) ** 3 * p * p)
        lo, hi = (x, hi) if q < k else (lo, x)
    return x


P = Plot(60, 316, 252, 34, (1.2, 3.5), (-6, 8))
P.line([(1.2, 0), (3.5, 0)], INK, "", 0.7)
for dc, color, dash in ((0, RED, "7 4"), (DC, INK, "")):
    P.line([(u, log10(K(1000 / u, dc))) for u in grid(1.2, 3.5, 30)], color, dash)
P.dot(1000 / T0, log10(K(T0, 0)))
P.dot(1000 / 700, log10(K(700, DC)))
P.text(1000 / T0, log10(K(T0, 0)), "298 K", anchor="end", dx=-9, dy=-2)
P.text(1000 / 700, log10(K(700, DC)), "700 K", dx=9, dy=9)
P.text(2.15, 2.6, "constant", RED, anchor="end")
P.text(2.15, 2.6, "enthalpy", RED, anchor="end", dy=15)
P.text(2.25, -1.0, "with heat capacities")
P.axes(same((1.5, 2, 2.5, 3, 3.5)), same(range(-6, 9, 2)), "1000 / temperature (1/K)", "log₁₀ K", "Constant")

Q = Plot(394, 640, 252, 34, (0, 300), (0, 70))
for T, color, dash in ((600, BLUE, "7 4"), (700, INK, ""), (800, RED, "2 4")):
    data = [(p, 100 * fraction(K(T, DC), p)) for p in [0.01, 3, 6, 10, 15, 20, 30, 40, 55] + grid(75, 300, 9)]
    Q.line(data, color, dash)
    Q.text(290, data[-1][1], f"{T} K", color, anchor="end", dy=-9)
Q.dot(200, 100 * fraction(K(700, DC), 200))
Q.text(200, 28, "28 %", anchor="middle", dy=18)
Q.axes(same(range(0, 301, 100)), same(range(0, 71, 10)), "pressure (bar)", "ammonia at equilibrium (mol %)", "Yield")

body = "\n".join(P.out + Q.out)
Path(__file__).with_suffix(".svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">\n{body}\n</svg>\n',
    encoding="utf-8")
