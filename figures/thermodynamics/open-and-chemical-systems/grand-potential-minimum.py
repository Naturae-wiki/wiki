"""Grand potential of 1 litre of ideal gas at 300 K.

Left: F(N) - mu N at fixed T, V and reservoir mu (that of the gas at 1 bar), against the amount N
in the vessel; the minimum is the grand potential, -pV = -100 J. Right: that minimum against mu;
the slope of the curve is minus the amount of gas.
Used by content/thermodynamics/open-and-chemical-systems/grand-potential.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/open-and-chemical-systems/grand-potential-minimum.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    """Italic symbol with a subscript."""
    return f'{it(s)}<tspan font-size="11" dy="4">{i}</tspan><tspan dy="-4">\u200b</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def dot(x, y, color=INK, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def arrow(x0, y0, x1, y1, color=INK, width=1.6):
    """Straight arrow with a filled head at (x1, y1)."""
    a, n = atan2(y1 - y0, x1 - x0), 8
    head = " ".join(f"{x1 - n * cos(a + s):.1f},{y1 - n * sin(a + s):.1f}" for s in (-0.4, 0.4))
    return (line([(x0, y0), (x1 - 6 * cos(a), y1 - 6 * sin(a))], color, width)
            + f'<polygon points="{x1:.1f},{y1:.1f} {head}" fill="{color}"/>')


class Plot:
    """Axes with a linear scale: pixel box (left, top, right, bottom), data ranges xr and yr."""

    def __init__(self, box, xr, yr, xticks, yticks, xlabel, ylabel):
        self.box, self.xr, self.yr = box, xr, yr
        l, t, r, b = box
        self.out = [line([(l, t), (l, b), (r, b)], width=1)]
        for v in xticks:
            x = self.x(v)
            self.out += [line([(x, b), (x, b + 4)], width=1), text(x, b + 17, num(v), anchor="middle")]
        for v in yticks:
            y = self.y(v)
            self.out += [line([(l - 4, y), (l, y)], width=1), text(l - 7, y + 4, num(v), anchor="end")]
        self.out.append(text((l + r) / 2, b + 37, xlabel, anchor="middle"))
        self.out.append(f'<text transform="translate({l - 45} {(t + b) / 2:.0f}) rotate(-90)" '
                        f'text-anchor="middle">{ylabel}</text>')

    def x(self, v):
        l, _, r, _ = self.box
        return l + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * (r - l)

    def y(self, v):
        _, t, _, b = self.box
        return b - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * (b - t)

    def p(self, x, y):
        return self.x(x), self.y(y)

    def curve(self, f, a, b, color, dash="", n=50, width=2):
        """Graph of f from a to b, leaving out points outside the vertical range."""
        pts = [(v, f(v)) for v in (a + (b - a) * i / n for i in range(n + 1))]
        self.out.append(line([self.p(v, w) for v, w in pts if self.yr[0] <= w <= self.yr[1]],
                             color, width, dash))

    def seg(self, x0, y0, x1, y1, color=INK, dash="", width=1.2):
        self.out.append(line([self.p(x0, y0), self.p(x1, y1)], color, width, dash))

    def label(self, x, y, s, color=INK, anchor="start", dx=0, dy=0):
        self.out.append(text(self.x(x) + dx, self.y(y) + dy, s, color, anchor))

    def dot(self, x, y, color=INK):
        self.out.append(dot(*self.p(x, y), color))


def num(v):
    return f"{v:g}".replace("-", "−")


def save(parts, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
            f'stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *parts, "</svg>"]) + "\n",
                                                  encoding="utf-8")


PV = 100.0                                  # J: 1 bar times 1 litre
N0 = PV / (8.314462618 * 300)               # mol in equilibrium with the reservoir


def phi(n):
    """F - mu N in joules with n = N / N0."""
    return PV * n * (log(n) - 1) if n > 0 else 0.0


a = Plot((64, 34, 310, 250), (0, 100), (-120, 40), (0, 20, 40, 60, 80, 100),
         (-120, -80, -40, 0, 40), f'amount in the vessel {it("N")} (mmol)',
         f'{it("F")}({it("N")}) − {it("μN")} (J)')
a.curve(lambda n: phi(n / 1000 / N0), 0, 100, BLUE, n=70)
n0 = 1000 * N0
a.seg(0, -PV, n0, -PV, INK, "3 3")
a.dot(n0, -PV, RED)
a.label(n0, -PV, f'minimum: Ω = −{it("pV")}', RED, dx=-8, dy=20)
a.out.append(arrow(*a.p(12, -28), *a.p(24, -74), GREEN))
a.out.append(arrow(*a.p(92, 6), *a.p(75, -52), GREEN))
a.label(18, -34, "gas enters", GREEN, dx=6)
a.label(77, -10, "gas leaves", GREEN, "end")
a.out.append(text(187, 18, "reservoir at 300 K, 1 bar", anchor="middle"))

b = Plot((408, 34, 646, 250), (-3, 1), (-280, 20), (-3, -2, -1, 0, 1), (-250, -200, -150, -100, -50, 0),
         f'({it("μ")} − {it("μ")}(1 bar)) / {it("RT")}', "Ω (J)")
b.curve(lambda m: -PV * exp(m), -3, 1, BLUE)
b.seg(-1, 0, 1, -2 * PV, RED, "7 4", 1.6)
b.dot(0, -PV, RED)
b.label(-0.1, -PV, f'slope −{it("N")}', RED, "end", dx=-4, dy=16)
b.label(-2.9, -62, "low pressure:", INK)
b.label(-2.9, -62, "few particles", INK, dy=15)
b.label(0.35, -232, "high pressure:", INK, "end")
b.label(0.35, -232, "many particles", INK, "end", dy=15)
b.out.append(text(527, 18, "changing the reservoir", anchor="middle"))
save(a.out + b.out, 660, 300)
