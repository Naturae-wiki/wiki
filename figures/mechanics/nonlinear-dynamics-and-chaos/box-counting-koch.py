"""Box counting on the Koch curve.

Left: the boxes of two grids that the curve enters. Right: number of boxes against 1/eps on
logarithmic axes, for a straight segment, the Koch curve and the Cantor set; the slope is the dimension.
Used by content/mechanics/nonlinear-dynamics-and-chaos/fractals.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/box-counting-koch.py
"""
from cmath import exp, pi
from math import floor, log, log10
from random import Random
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


class Panel:
    """Plot area: maps data to pixels and draws the frame, ticks and labels."""

    def __init__(self, left, right, top, bottom, xlim, ylim):
        self.box = left, right, top, bottom
        self.xlim, self.ylim = xlim, ylim

    def x(self, v):
        a, b = self.xlim
        return self.box[0] + (v - a) / (b - a) * (self.box[1] - self.box[0])

    def y(self, v):
        a, b = self.ylim
        return self.box[3] - (v - a) / (b - a) * (self.box[3] - self.box[2])

    def frame(self, xticks, yticks):
        l, r, t, b = self.box
        d = "".join(f"M{self.x(v):.1f} {b}v4" for v, _ in xticks)
        d += "".join(f"M{l} {self.y(v):.1f}h-4" for v, _ in yticks)
        out.append(f'<path d="M{l} {t}V{b}H{r}V{t}Z{d}" fill="none" stroke="{INK}"/>')
        for v, s in xticks:
            text(self.x(v), b + 17, s, "middle")
        for v, s in yticks:
            text(l - 7, self.y(v) + 4, s, "end")

    def line(self, pts, color, width=1.6, dash=""):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        s = " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in pts)
        out.append(f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')

    def dots(self, pts, color, size=1.5):
        """Many small dots, as one path with relative moves on a half-pixel grid."""
        grid = sorted({(round(2 * self.x(a)), round(2 * self.y(b))) for a, b in pts})
        d, px, py = "", 0, 0
        for a, b in grid:
            d += f"m{a - px} {b - py}h0"
            px, py = a, b
        out.append(f'<path transform="scale(.5)" d="{d}" fill="none" stroke="{color}" '
                   f'stroke-width="{2 * size}" stroke-linecap="round"/>')


def text(x, y, s, anchor="start", color=INK, size=None, rotate=False):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    c = f' fill="{color}"' if color != INK else ""
    f = f' font-size="{size}"' if size else ""
    p = f'transform="translate({x:.1f} {y:.1f}) rotate(-90)"' if rotate else f'x="{x:.1f}" y="{y:.1f}"'
    out.append(f'<text {p}{a}{c}{f}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def num(v):
    return f"{v:g}".replace("-", "−")


def ticks(*vals):
    return [(v, num(v)) for v in vals]



def koch(level):
    """Vertices of the Koch curve on the unit interval, as complex numbers."""
    pts = [0j, 1 + 0j]
    for _ in range(level):
        new = []
        for a, b in zip(pts, pts[1:]):
            s = (b - a) / 3
            new += [a, a + s, a + s + s * exp(1j * pi / 3), a + 2 * s]
        pts = new + [pts[-1]]
    return pts


FINE = koch(8)                           # segments of length 3^-8, far below every box used


def boxes(n, dx=0.0, dy=0.0):
    """Boxes of side 1/n entered by the curve, on a grid shifted by (dx, dy) box sides."""
    return {(floor(z.real * n + dx - 1e-9), floor(z.imag * n + dy + 1e-9)) for z in FINE}


def mean_boxes(n, tries=40):
    """Number of boxes averaged over random positions of the grid."""
    rng = Random(1)
    return sum(len(boxes(n, rng.random(), rng.random())) for _ in range(tries)) / tries


for top, n in ((46, 8), (196, 32)):
    p = Panel(16, 316, top, top + 100, (0, 1), (0, 1 / 3))
    side = 300 / n
    found = {b for b in boxes(n) if b[0] >= 0}
    d = "".join(f"M{16 + i * side:g} {top + 100 - j * side:g}v{-side:g}h{side:g}v{side:g}z" for i, j in sorted(found))
    out.append(f'<path d="{d}" fill="#efe2cd" stroke="{OCHRE}" stroke-width=".8"/>')
    p.line([(z.real, z.imag) for z in koch(4 if n > 8 else 3)], INK, 1.2)
    text(16, top - 4, f'{it("ε")} = 1/{n}:')
    text(16, top + 12, f'{it("N")} = {len(found)} boxes')
text(16, 320, "shaded: boxes the curve enters", color=OCHRE)

g = Panel(388, 648, 32, 276, (0, 2.8), (0, 3.6))
g.frame([(v, f'10<tspan dy="-5" font-size="11">{v}</tspan>') for v in (0, 1, 2)],
        [(v, f'10<tspan dy="-5" font-size="11">{v}</tspan>') for v in (0, 1, 2, 3)])
counts = [(2 ** k, mean_boxes(2 ** k)) for k in range(1, 10)]
print("Koch:", counts)
ln = [(log(a), log(b)) for a, b in counts[2:]]
mx, my = sum(a for a, _ in ln) / len(ln), sum(b for _, b in ln) / len(ln)
slope = sum((a - mx) * (b - my) for a, b in ln) / sum((a - mx) ** 2 for a, _ in ln)
print("fitted slope from 1/8 to 1/512:", round(slope, 3))
c0 = my - slope * mx
g.line([(v, (c0 + slope * v * log(10)) / log(10)) for v in (0.3, 2.75)], RED, 1.4)
g.line([(0, 0), (2.8, 2.8)], GREEN, 1.4, "6 4")
g.line([(0, 0), (2.8, 2.8 * log(2) / log(3))], BLUE, 1.4, "2 3")
for a, b in counts:
    out.append(f'<circle cx="{g.x(log10(a)):.1f}" cy="{g.y(log10(b)):.1f}" r="3.6" fill="{RED}"/>')
for k in range(1, 10):
    a = k * log10(2)
    out.append(f'<rect x="{g.x(a) - 3:.1f}" y="{g.y(a) - 3:.1f}" width="6" height="6" fill="{GREEN}"/>')
for k in range(1, 6):
    a, b = g.x(k * log10(3)), g.y(k * log10(2))
    out.append(f'<path d="M{a:.1f} {b - 4.5:.1f}l4.5 8h-9z" fill="{BLUE}"/>')
text(476, 84, f'Koch curve, slope {slope:.2f}', "middle", RED)
text(642, 200, "segment, 1", "end", GREEN)
text(640, 256, "Cantor set, 0.63", "end", BLUE)
text(518, 314, f'1/{it("ε")}', "middle")
text(348, 154, f'number of boxes {it("N")}', "middle", rotate=True)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
