"""Ideal Stirling cycle of 1 mol of helium between 300 K and 900 K, volumes 10 and 20 L.

Left: p-V diagram. Right: T-S diagram; the two isochores are the same curve shifted sideways, so the
heat given up in step 4 (dotted hatch area) equals the heat needed in step 2.
Used by content/thermodynamics/second-law/stirling-and-brayton-cycles.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/stirling-cycle-regenerator.py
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


R = 8.314462
CV = 1.5 * R
TC, TH, V1, V2 = 300.0, 900.0, 20.0, 10.0  # K and litres


def p(T, V):
    """Pressure in bar of 1 mol at T (K) in V (L)."""
    return R * T / (V * 1e-3) / 1e5


P = Plot(56, 306, 256, 34, (8, 22), (0, 8))
hot = [(v, p(TH, v)) for v in grid(V2, V1, 24)]
cold = [(v, p(TC, v)) for v in grid(V2, V1, 24)]
P.area(hot + cold[::-1], OCHRE)
P.line(hot, RED)
P.line(cold, BLUE)
for V in (V1, V2):
    P.line([(V, p(TC, V)), (V, p(TH, V))], GREEN, "6 4")
for n, T, V, dx, dy in ((1, TC, V1, 8, 6), (2, TC, V2, -14, 6), (3, TH, V2, -14, 2), (4, TH, V1, 8, 2)):
    P.dot(V, p(T, V))
    P.text(V, p(T, V), str(n), dx=dx, dy=dy)
P.text(14.2, 5.7, "900 K, heat in", RED)
P.text(14.5, 1.0, "300 K, heat out", BLUE, anchor="middle")
P.text(14.4, 3.2, "work", anchor="middle")
P.axes(same((10, 15, 20)), same(range(0, 9, 2)), "volume (L)", "pressure (bar)", "Pressure and volume")

ds = R * log(V1 / V2)
rise = CV * log(TH / TC)
left = [(CV * log(T / TC), T) for T in grid(TC, TH, 24)]
right = [(s + ds, T) for s, T in left]
Q = Plot(400, 648, 256, 34, (-2, 21), (0, 1000))
Q.area([(0, 0)] + left + [(rise, 0)], GREEN, 0.18)
Q.line(left, GREEN, "6 4")
Q.line(right, GREEN, "6 4")
Q.line([(0, TC), (ds, TC)], BLUE)
Q.line([(rise, TH), (rise + ds, TH)], RED)
Q.line([(ds, 0), (ds, TC)], GREEN, "2 3", 1)
Q.line([(rise + ds, 0), (rise + ds, TH)], GREEN, "2 3", 1)
for n, s, T, dx, dy in ((1, ds, TC, 7, 14), (2, 0, TC, -12, -4), (3, rise, TH, -14, 0), (4, rise + ds, TH, -4, -8)):
    Q.dot(s, T)
    Q.text(s, T, str(n), dx=dx, dy=dy)
for i, s in enumerate(("7.48 kJ", "stored, then", "returned")):
    Q.text(9.8, 180, s, GREEN, anchor="middle", dy=15 * i)
Q.axes(same(range(0, 21, 5)), same(range(0, 1001, 300)), "entropy above state 2, J/K", "temperature (K)",
       "Temperature and entropy", 42)

body = "\n".join(P.out + Q.out)
Path(__file__).with_suffix(".svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">\n{body}\n</svg>\n',
    encoding="utf-8")
