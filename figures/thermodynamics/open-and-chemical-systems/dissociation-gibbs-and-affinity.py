"""Dissociation N2O4 -> 2 NO2 of ideal gases at 298.15 K, starting from 1 mol of N2O4.

Left: Gibbs energy relative to pure N2O4 at 1 bar against the extent of reaction; the entropy of
mixing pulls the curve below the straight line. Right: affinity -dG/dxi at 1 and at 10 bar;
equilibrium is where it crosses zero.
Used by content/thermodynamics/open-and-chemical-systems/chemical-equilibrium.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/open-and-chemical-systems/dissociation-gibbs-and-affinity.py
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


RT = 8.314462618 * 298.15 / 1000            # kJ/mol
DG = 57.23 - 298.15 * (2 * 240.1 - 304.29) / 1000  # standard reaction Gibbs energy, kJ/mol
K = exp(-DG / RT)


def gibbs(z):
    """G - G(pure N2O4) in kJ at 1 bar for extent z in mol."""
    n = 1 + z
    mix = (1 - z) * log((1 - z) / n) if z < 1 else 0
    mix += 2 * z * log(2 * z / n) if z > 0 else 0
    return z * DG + RT * mix


def affinity(z, p):
    return -DG - RT * log(4 * z * z / (1 - z * z) * p)


def eq(p):
    return sqrt(K / (K + 4 * p))


a = Plot((58, 34, 312, 250), (0, 1), (-2, 5), (0, 0.2, 0.4, 0.6, 0.8, 1), (-2, -1, 0, 1, 2, 3, 4, 5),
         f'extent of reaction {it("ξ")} (mol)', f'{it("G")} − {it("G")}(pure N₂O₄) (kJ)')
a.curve(gibbs, 0, 1, BLUE, n=80)
a.curve(lambda z: z * DG, 0, 1, INK, "3 3", n=1, width=1.5)
z = 0.5
a.out.append(arrow(*a.p(z, z * DG), *a.p(z, gibbs(z)), GREEN))
a.label(z, 0.75, "mixing", GREEN, "end", dx=-7)
a.dot(eq(1), gibbs(eq(1)), RED)
a.label(eq(1), gibbs(eq(1)), f'equilibrium, {it("ξ")} = {eq(1):.2f}', RED, dx=-30, dy=20)
a.label(0.56, 3.1, "no mixing", INK, "end")
a.out.append(text(185, 18, "N₂O₄ → 2 NO₂ at 298 K, 1 bar", anchor="middle"))

b = Plot((402, 34, 646, 250), (0, 0.6), (-12, 12), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), (-10, -5, 0, 5, 10),
         f'extent of reaction {it("ξ")} (mol)', "affinity (kJ/mol)")
b.seg(0, 0, 0.6, 0, INK, "", 1)
for p, c, d in ((1, BLUE, ""), (10, OCHRE, "8 4")):
    b.curve(lambda z: affinity(z, p), 0.004, 0.6, c, d, n=120)
    b.dot(eq(p), 0, RED)
b.label(0.45, -3.4, "1 bar", BLUE)
b.label(0.27, -9.4, "10 bar", OCHRE, "end")
b.label(0.25, 9.5, "above zero: forward", GREEN)
b.label(0.25, 9.5, "below zero: backward", GREEN, dy=17)
b.out.append(text(524, 18, "affinity at two pressures", anchor="middle"))
save(a.out + b.out, 660, 300)
