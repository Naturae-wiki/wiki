"""Diesel and Otto cycles compared (air standard, gamma = 1.4).

Left: ideal efficiency against compression ratio for cut-off ratios 1 (Otto), 2 and 4.
Right: T-S diagram of an Otto and a Diesel cycle with the same compression ratio 18 and the same
heat supplied, starting from air at 300 K.
Used by content/thermodynamics/second-law/diesel-cycle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/diesel-efficiency-and-heat-rejected.py
"""
from math import exp, hypot, log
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


G, CV = 1.4, 0.718  # heat capacity ratio; specific heat of air in kJ/(kg K)


def eta(r, rc):
    """Ideal Diesel efficiency; rc = 1 is the Otto limit."""
    f = 1 if rc == 1 else (rc**G - 1) / (G * (rc - 1))
    return 1 - f / r ** (G - 1)


P = Plot(56, 316, 256, 34, (0, 24), (0, 80))
for rc, color, dash in ((1, INK, ""), (2, RED, "7 4"), (4, BLUE, "2 4")):
    P.line([(r, 100 * eta(r, rc)) for r in grid(max(rc, 1), 24, 40)], color, dash)
P.dot(10, 100 * eta(10, 1))
P.dot(18, 100 * eta(18, 2), RED)
P.text(10, 60.2, "60 %", anchor="end", dx=-4, dy=-8)
P.text(20.9, 61.6, "63 %", RED, anchor="middle", dy=4)
for i, (s, c, d) in enumerate((("cut-off ratio 1 (Otto)", INK, ""),
                               ("cut-off ratio 2", RED, "7 4"), ("cut-off ratio 4", BLUE, "2 4"))):
    P.line([(8.5, 22 - 7 * i), (11, 22 - 7 * i)], c, d)
    P.text(11.6, 22 - 7 * i, s, dy=4)
P.axes(same(range(0, 25, 4)), same(range(0, 81, 20)), "compression ratio", "ideal efficiency (%)", "Efficiency")

T1, r, rc = 300.0, 18, 2
T2 = T1 * r ** (G - 1)
T3 = rc * T2
T4 = T1 * rc**G
heat = G * CV * (T3 - T2)
T3o = T2 + heat / CV
T4o = T3o / r ** (G - 1)
Sd, So = G * CV * log(T3 / T2), CV * log(T3o / T2)
Q = Plot(408, 648, 256, 34, (-0.05, 0.8), (0, 2500))
low = [(s, T1 * exp(s / CV)) for s in grid(0, Sd, 20)]
Q.area([(So, 0), (So, T4o)] + [p for p in low if p[0] > So] + [(Sd, 0)], RED, 0.25)
Q.line(low, INK)
Q.line([(0, T1), (0, T2)], INK)
Q.line([(s, T2 * exp(s / CV)) for s in grid(0, So, 20)] + [(So, T4o)], INK)
Q.line([(s, T2 * exp(s / (G * CV))) for s in grid(0, Sd, 20)] + [(Sd, T4)], RED, "7 4")
Q.text(0.6, 2290, "Otto", anchor="end", dx=-8)
Q.text(Sd, T3, "Diesel", RED, dx=-10, dy=-8)
Q.text(0.0, T1, "1", anchor="end", dx=-4, dy=8)
Q.text(0.0, T2, "2", anchor="end", dx=-4, dy=4)
Q.text(0.30, 170, "extra heat rejected", RED, anchor="middle")
Q.arrow((0.555, 190), (0.65, 330), RED)
Q.axes(same((0, 0.2, 0.4, 0.6, 0.8)), same(range(0, 2501, 500)), "entropy above state 1, kJ/(kg K)", "temperature (K)",
       "Same heat, same compression", 46)

body = "\n".join(P.out + Q.out)
Path(__file__).with_suffix(".svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">\n{body}\n</svg>\n',
    encoding="utf-8")
