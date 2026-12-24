"""Gibbs-Duhem relation in a binary mixture with g_mix/RT = xA ln xA + xB ln xB + W xA xB, W = 1.

Left: the tangent to the Gibbs energy of mixing per mole meets the two sides at the chemical
potentials of A and B relative to the pure liquids. Right: those potentials against composition,
with the tangents at xB = 0.3, whose slopes are in the ratio -xB : xA.
Used by content/thermodynamics/open-and-chemical-systems/euler-relation-and-gibbs-duhem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/open-and-chemical-systems/gibbs-duhem-binary-mixture.py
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


W, X = 1.0, 0.3


def mu_a(x):
    return log(1 - x) + W * x * x


def mu_b(x):
    return log(x) + W * (1 - x) ** 2


def g(x):
    return (1 - x) * mu_a(x) + x * mu_b(x) if 0 < x < 1 else 0.0


ma, mb = mu_a(X), mu_b(X)
a = Plot((60, 34, 300, 250), (0, 1), (-0.9, 0.1), (0, 0.3, 0.5, 1), (-0.8, -0.6, -0.4, -0.2, 0),
         f'mole fraction {sub("x", "B")}', f'mixing energy {sub("g", "mix")} / {it("RT")}')
a.curve(g, 0, 1, BLUE, n=80)
a.seg(1, -0.9, 1, 0.1, INK, "", 1)
a.seg(0, ma, 1, mb, RED, "7 4", 1.8)
a.seg(X, -0.9, X, g(X), INK, "2 3")
a.dot(X, g(X), INK)
a.dot(0, ma, RED)
a.dot(1, mb, RED)
a.label(0, ma, f'Δ{sub("μ", "A")}', RED, dx=9, dy=36)
a.label(1, mb, f'Δ{sub("μ", "B")}', RED, "end", dx=-9, dy=14)
a.out.append(text(180, 18, "tangent construction", anchor="middle"))

b = Plot((400, 34, 646, 250), (0, 1), (-3, 0.4), (0, 0.3, 0.5, 1), (-3, -2, -1, 0),
         f'mole fraction {sub("x", "B")}', f'Δ{it("μ")} / {it("RT")}')
b.curve(mu_a, 0, 0.985, BLUE, n=120)
b.curve(mu_b, 0.01, 1, OCHRE, "8 4", n=120)
b.seg(X, -3, X, 0.2, INK, "2 3")
sa, sb = -1 / (1 - X) + 2 * W * X, 1 / X - 2 * W * (1 - X)   # slopes at X
for m, s, c in ((ma, sa, BLUE), (mb, sb, OCHRE)):
    b.seg(X - 0.17, m - 0.17 * s, X + 0.17, m + 0.17 * s, RED, "", 1.5)
    b.dot(X, m, c)
b.label(0.86, -1.9, f'Δ{sub("μ", "A")}', BLUE, "end")
b.label(0.10, -2.55, f'Δ{sub("μ", "B")}', OCHRE, "start")
b.label(X, ma, f"slope {sa:.2f}".replace("-", "−"), RED, dx=10, dy=-12)
b.label(X, mb, f"slope +{sb:.2f}", RED, dx=10, dy=22)
b.out.append(text(523, 18, f'at {sub("x", "B")} = 0.3: 0.7(−0.83) + 0.3(1.93) = 0', anchor="middle"))
save(a.out + b.out, 660, 300)
