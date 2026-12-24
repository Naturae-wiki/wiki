"""Left: the four basic reversible processes of an ideal diatomic gas through one state (300 K).
Right: the Otto cycle of the worked example (compression ratio 10, 1800 kJ/kg) on the T-S diagram,
with its mean temperatures of heat supply and rejection.
Used by content/thermodynamics/second-law/temperature-entropy-diagrams.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/ts-processes-and-mean-temperatures.py
"""
from math import exp, hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320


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
P = Plot(56, 296, 266, 34, (-16, 16), (150, 550))
for C, color, dash, name in ((2.5 * R, RED, "", "V"), (3.5 * R, BLUE, "7 4", "p")):
    P.line([(s, 300 * exp(s / C)) for s in grid(-13, 12, 25) if 300 * exp(s / C) < 545], color, dash)
P.line([(-15, 300), (15, 300)], INK, "2 4")
P.line([(0, 160), (0, 540)], GREEN, "10 3 2 3")
P.dot(0, 300)
P.text(0, 505, "constant", RED, dx=6)
P.text(0, 505, "volume", RED, dx=6, dy=15)
P.text(15.5, 368, "constant", BLUE, anchor="end")
P.text(15.5, 368, "pressure", BLUE, anchor="end", dy=15)
P.text(15.5, 300, "isotherm", anchor="end", dy=17)
P.text(0, 200, "adiabat", GREEN, dx=7)
P.axes(same((-10, 0, 10)), same(range(200, 501, 100)), "entropy change (J/K per mole)", "temperature (K)",
       "Four processes", 42)

CV, T1, r = 0.718, 300.0, 10
T2 = T1 * r**0.4
T3 = T2 + 1800 / CV
T4 = T3 / r**0.4
ds = CV * log(T3 / T2)
top = [(s, T2 * exp(s / CV)) for s in grid(0, ds, 24)]
bot = [(s, T1 * exp(s / CV)) for s in grid(0, ds, 24)]
hot, cold = 1800 / ds, CV * (T4 - T1) / ds
Q = Plot(400, 626, 266, 34, (-0.12, 1.25), (0, 3500))
Q.area(top + bot[::-1], OCHRE, 0.3)
Q.area([(0, 0)] + bot + [(ds, 0)], BLUE, 0.15)
Q.line([(0, T1), (0, T3), (ds, T3), (ds, T1), (0, T1)], GREEN, "2 4", 1.5)
Q.line([(0, T1)] + top, INK)
Q.line([(ds, T3)] + bot[::-1], INK)
Q.line([(0, hot), (ds, hot)], RED, "7 4", 1.5)
Q.line([(0, cold), (ds, cold)], BLUE, "7 4", 1.5)
Q.text(0.05, hot, f"mean {hot:.0f} K", RED, dy=-6)
Q.text(ds, cold, f"{cold:.0f} K", BLUE, anchor="end", dx=-6, dy=15)
Q.text(0.62, 1240, "work", anchor="middle")
Q.text(0.55, 3010, "Carnot rectangle", GREEN, anchor="middle")
for n, s, T, dx, dy in ((1, 0, T1, -12, 6), (2, 0, T2, -12, 4), (3, ds, T3, 6, 2), (4, ds, T4, 6, 5)):
    Q.dot(s, T)
    Q.text(s, T, str(n), dx=dx, dy=dy)
Q.axes(same((0, 0.5, 1)), same(range(0, 3501, 1000)), "entropy above state 1, kJ/(kg K)", "temperature (K)",
       "Otto cycle", 46)

body = "\n".join(P.out + Q.out)
Path(__file__).with_suffix(".svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">\n{body}\n</svg>\n',
    encoding="utf-8")
