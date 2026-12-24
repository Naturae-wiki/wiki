"""Chemical potential of an ideal gas: logarithm of the pressure, and balance with gravity.

Left: mu - mu(1 bar) = RT ln(p / 1 bar) at 298.15 K, with equal steps for each doubling of p.
Right: isothermal nitrogen atmosphere at 290 K; RT ln(p(h)/p(0)) and Mgh add up to a constant.
Used by content/thermodynamics/open-and-chemical-systems/chemical-potential.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/open-and-chemical-systems/chemical-potential-gas-and-height.py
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


R = 8.314462618
RT, RT_AIR = R * 298.15 / 1000, R * 290 / 1000      # kJ/mol
MG = 0.0280134 * 9.81                               # nitrogen: kJ/mol per km

a = Plot((56, 34, 312, 250), (0, 4.2), (-6, 4), (0, 1, 2, 3, 4), (-6, -4, -2, 0, 2, 4),
         f'pressure {it("p")} (bar)', f'{it("μ")} − {it("μ")}(1 bar) (kJ/mol)')
a.curve(lambda p: RT * log(p), 0.09, 4.2, BLUE, n=90)
for p in (0.25, 0.5, 1, 2):                         # doublings of the pressure
    lo, hi = RT * log(p), RT * log(2 * p)
    a.seg(p, lo, 2 * p, lo, INK, "3 3")
    a.out.append(arrow(*a.p(2 * p, lo), *a.p(2 * p, hi), RED))
for p in (0.25, 0.5, 1, 2, 4):
    a.dot(p, RT * log(p), BLUE)
a.label(1.55, -3.3, "each doubling of the", RED)
a.label(1.55, -3.3, f"pressure adds {RT * log(2):.2f} kJ/mol", RED, dy=16)
a.out.append(text(184, 18, "ideal gas at 298 K", anchor="middle"))

b = Plot((402, 34, 646, 250), (0, 10), (-3, 3), (0, 2, 4, 6, 8, 10), (-3, -2, -1, 0, 1, 2, 3),
         f'height {it("h")} (km)', "energy per mole (kJ/mol)")
b.curve(lambda h: MG * h, 0, 10, OCHRE, "8 4", n=1)
b.curve(lambda h: RT_AIR * log(exp(-MG * h / RT_AIR)), 0, 10, BLUE, n=1)
b.curve(lambda h: 0, 0, 10, INK, "2 3", n=1, width=2.5)
b.label(5.6, 2.3, f'gravity {it("Mgh")}', OCHRE, "end")
b.label(9.9, 0.18, "sum: uniform", INK, "end")
b.label(5.3, -2.3, f'gas: {it("RT")} ln({it("p")}/{it("p")}₀)', BLUE, "end")
b.out.append(text(524, 18, "nitrogen column at 290 K", anchor="middle"))
save(a.out + b.out, 660, 300)
