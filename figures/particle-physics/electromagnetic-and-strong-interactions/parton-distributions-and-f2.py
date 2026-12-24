"""Model parton distributions and the structure functions they give.

Left: x f(x) of a simple illustrative set that satisfies the number and momentum sum rules.
Right: F2 of the proton and of the neutron built from it, and their difference.
Used by content/particle-physics/electromagnetic-and-strong-interactions/parton-model.md.
Run: python figures/particle-physics/electromagnetic-and-strong-interactions/parton-distributions-and-f2.py
"""

from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """Text at (x, y); box > 0 puts a white rectangle of that width behind it."""
    left = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
    rect = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>'
    return (rect if box else "") + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                                    f'fill="{color}" font-size="{size}">{s}</text>')


def line(pts, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


class Axes:
    """Linear or logarithmic plot frame mapping data to pixels."""

    def __init__(self, box, xlim, ylim, logx=False, logy=False):
        self.x0, self.y0, self.x1, self.y1 = box  # left, top, right, bottom
        self.fx = log10 if logx else float
        self.fy = log10 if logy else float
        self.xlim, self.ylim = [self.fx(v) for v in xlim], [self.fy(v) for v in ylim]

    def x(self, v):
        a, b = self.xlim
        return self.x0 + (self.fx(v) - a) / (b - a) * (self.x1 - self.x0)

    def y(self, v):
        a, b = self.ylim
        return self.y1 - (self.fy(v) - a) / (b - a) * (self.y1 - self.y0)

    def curve(self, f, xs, color, dash="", width=2):
        """Curve y = f(x), keeping the points inside the frame."""
        pts = [(self.x(v), self.y(f(v))) for v in xs]
        return line([p for p in pts if self.y0 - 1 <= p[1] <= self.y1 + 1], color, dash, width)

    def frame(self, xticks, yticks, xlabel, ylabel):
        """Axes with (value, label) ticks."""
        out = [line([(self.x0, self.y0), (self.x0, self.y1), (self.x1, self.y1)], width=1)]
        for v, s in xticks:
            out.append(line([(self.x(v), self.y1), (self.x(v), self.y1 + 4)], width=1))
            out.append(text(self.x(v), self.y1 + 17, s, "middle"))
        for v, s in yticks:
            out.append(line([(self.x0 - 4, self.y(v)), (self.x0, self.y(v))], width=1))
            out.append(text(self.x0 - 7, self.y(v) + 4, s, "end"))
        out.append(text((self.x0 + self.x1) / 2, self.y1 + 36, xlabel, "middle"))
        out.append(f'<text transform="translate({self.x0 - 42} {(self.y0 + self.y1) / 2:.0f}) '
                   f'rotate(-90)" text-anchor="middle">{ylabel}</text>')
        return "\n".join(out)


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


def sup(n):
    """Power of ten as text."""
    return "10" + str(n).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


A, B, C = 3.9627, 2.3281, 2.726  # fixed by two valence u, one valence d, total momentum 1
uv = lambda x: A * x**0.7 * (1 - x) ** 3  # these are x times the distributions
dv = lambda x: B * x**0.7 * (1 - x) ** 4
sea = lambda x: 0.2 * (1 - x) ** 7  # x ubar = x dbar
ss = lambda x: 0.1 * (1 - x) ** 7  # x s = x sbar
glue = lambda x: C * (1 - x) ** 5
f2p = lambda x: (4 * (uv(x) + 2 * sea(x)) + dv(x) + 2 * sea(x) + 2 * ss(x)) / 9
f2n = lambda x: (4 * (dv(x) + 2 * sea(x)) + uv(x) + 2 * sea(x) + 2 * ss(x)) / 9
xs = [i / 80 for i in range(81)]
ticks = [(v / 10, f"{v / 10:g}") for v in range(0, 11, 2)]
L = Axes((60, 25, 325, 260), (0, 1), (0, 0.8))
R = Axes((400, 25, 645, 260), (0, 1), (0, 0.5))
out = [L.frame(ticks, [(v / 10, f"{v / 10:g}") for v in range(0, 9, 2)],
               "momentum fraction x", "x f(x)"),
       R.frame(ticks, [(v / 10, f"{v / 10:g}") for v in range(6)], "momentum fraction x", "F₂"),
       L.curve(uv, xs, BLUE), L.curve(dv, xs, RED, "8 4"),
       L.curve(lambda x: glue(x) / 4, xs, GREEN, "10 3 2 3"), L.curve(sea, xs, INK, "2 3"),
       R.curve(f2p, xs, BLUE), R.curve(f2n, xs, RED, "8 4"),
       R.curve(lambda x: f2p(x) - f2n(x), xs, INK, "2 3"),
       text(L.x(0.43), L.y(0.5), "u valence", color=BLUE),
       text(L.x(0.27), L.y(0.265), "d valence", color=RED, box=60),
       text(L.x(0.06), L.y(0.7), "gluons ÷ 4", color=GREEN, box=66),
       text(L.x(0.02), L.y(0.03), "sea ū", box=36),
       text(R.x(0.36), R.y(0.31), "proton", color=BLUE),
       text(R.x(0.08), R.y(0.17), "neutron", color=RED),
       text(R.x(0.06), R.y(0.025), "difference", box=62)]
save(out, 660, 310)
