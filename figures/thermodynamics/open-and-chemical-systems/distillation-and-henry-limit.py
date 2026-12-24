"""Ideal and non-ideal solutions.

Left: benzene-toluene at 80 C as an ideal solution: total pressure against the composition of the
liquid (line) and of the vapour (dashed curve), with three stages of distillation from x = 0.5.
Right: partial pressure of a component with activity coefficient ln(gamma) = (1 - x)^2, between
its limits: Raoult's law near x = 1 and Henry's law near x = 0.
Used by content/thermodynamics/open-and-chemical-systems/solutions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/open-and-chemical-systems/distillation-and-henry-limit.py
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


PB, PT = 101.0, 39.0                        # vapour pressures at 80 C, kPa


def bubble(x):
    return x * PB + (1 - x) * PT


def dew(y):
    return 1 / (y / PB + (1 - y) / PT)


a = Plot((62, 34, 308, 250), (0, 1), (30, 110), (0, 0.2, 0.4, 0.6, 0.8, 1), (40, 60, 80, 100),
         "mole fraction of benzene", "pressure (kPa)")
a.curve(bubble, 0, 1, BLUE, n=1)
a.curve(dew, 0, 1, OCHRE, "7 4")
x = 0.5
a.dot(x, bubble(x), RED)
for i in range(3):
    p = bubble(x)
    y = x * PB / p
    a.out.append(arrow(*a.p(x, p), *a.p(y, p), RED))
    if i < 2:
        a.out.append(arrow(*a.p(y, p), *a.p(y, bubble(y)), RED))
    x = y
a.label(0.17, 57, "liquid", BLUE, "end", dx=12)
a.label(0.62, 48, "vapour", OCHRE)
a.label(0.47, 73, "start", RED, "end")
a.out.append(text(185, 18, "benzene–toluene at 80 °C", anchor="middle"))

b = Plot((402, 34, 646, 250), (0, 1), (0, 1.2), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1, 1.2),
         f'mole fraction {it("x")}', f'partial pressure {it("p")}/{it("p")}*')
b.curve(lambda x: x * exp((1 - x) ** 2), 0, 1, BLUE)
b.seg(0, 0, 1, 1, INK, "2 3", 1.6)
b.seg(0, 0, 0.43, 0.43 * e, OCHRE, "8 4", 1.8)
b.label(0.41, 1.1, "Henry", OCHRE, "end", dx=-6)
b.label(0.67, 0.5, "Raoult", INK, dx=4, dy=8)
b.label(0.50, 0.70, "solution", BLUE, "end", dx=22, dy=-8)
b.out.append(text(524, 18, "a non-ideal component", anchor="middle"))
save(a.out + b.out, 660, 300)
