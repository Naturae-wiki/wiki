"""A typical noise spectrum, and the uncertainty left after averaging for a time T.

Left: noise density against frequency for white noise of 10 nV per root hertz with a flicker corner
at 10 Hz, slow drift below 0.01 Hz, and interference lines from the mains at 50 and 150 Hz (heights
illustrative). Right: Allan deviation computed from the same white, flicker and drift terms.
Used by content/experimental-methods/instrumentation/noise-in-measurements.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/instrumentation/noise-spectrum-and-averaging.py
"""
from math import log, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def line(points, color=INK, width=1.5, dash=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def text(x, y, s, color=INK, anchor="start", size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    text(0, 0, s, anchor="middle", extra=f' transform="translate({x} {y}) rotate(-90)"')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(a, b, after=""):
    """Symbol with a subscript, then more text back on the baseline."""
    return f'{it(a)}<tspan font-size="10" dy="4">{b}</tspan><tspan dy="-4">{after}</tspan>'


def dot(x, y, color=INK, r=3, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


def box(x, y, w, h, color=INK):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{color}" '
               f'stroke-width="1.5"/>')


def head(x, y, d, color=INK):
    """Arrowhead with its tip at (x, y), pointing r, l, u or d."""
    p = {"r": "-9 -4v8", "l": "9 -4v8", "u": "-4 9h8", "d": "-4 -9h8"}[d]
    out.append(f'<path d="M{x:.1f} {y:.1f}l{p}z" fill="{color}"/>')


W, H = 660, 300
WHITE = 100.0                   # nV^2/Hz
FLICKER = WHITE * 10.0          # nV^2: equals the white noise at 10 Hz
DRIFT = FLICKER * 0.01          # nV^2 Hz: equals the flicker noise at 0.01 Hz


def density(f):
    return sqrt(WHITE + FLICKER / f + DRIFT / f ** 2)


def allan(t):
    return sqrt(WHITE / (2 * t) + 2 * log(2) * FLICKER + 2 * pi ** 2 / 3 * DRIFT * t)


class Plot:
    """Logarithmic axes; limits are powers of ten."""

    def __init__(self, x0, x1, xlim, ylim):
        self.x0, self.x1, self.xlim, self.ylim = x0, x1, xlim, ylim
        line([(x0, 42), (x0, 240), (x1, 240)], width=1)

    def x(self, v):
        a, b = self.xlim
        return self.x0 + (log10(v) - a) / (b - a) * (self.x1 - self.x0)

    def y(self, v):
        a, b = self.ylim
        return 240 - (log10(v) - a) / (b - a) * 198

    def ticks(self, xs, ys):
        for v, s in xs:
            line([(self.x(v), 240), (self.x(v), 244)], width=1)
            text(self.x(v), 258, s, anchor="middle")
        for v in ys:
            line([(self.x0 - 4, self.y(v)), (self.x0, self.y(v))], width=1)
            text(self.x0 - 7, self.y(v) + 4, v, anchor="end")

    def curve(self, f, a, b, *style):
        n = 50
        v = [a * (b / a) ** (i / n) for i in range(n + 1)]
        line([(self.x(t), self.y(f(t))) for t in v], *style)


p = Plot(68, 315, (-3, 4), (0, 4))
p.ticks([(1e-3, "0.001"), (1e-1, "0.1"), (10, "10"), (1000, "1000")], [1, 10, 100, 1000, 10000])
p.curve(density, 1e-3, 1e4, INK, 2.2)
line([(p.x(10), p.y(10)), (p.x(10), 240)], BLUE, 1.2, "3 3")
for f, h in ((50, 1500), (150, 300)):
    line([(p.x(f), p.y(density(f))), (p.x(f), p.y(h))], RED, 2.2)
text(p.x(50) + 6, p.y(1500) + 6, "mains", RED)
text(p.x(0.004), p.y(4000), "drift")
text(p.x(0.15), p.y(180), "flicker")
text(p.x(600), p.y(10) - 10, "white")
text(p.x(10) - 6, p.y(1.8), "corner", BLUE, "end")
text(192, 284, "frequency (Hz)", anchor="middle")
vtext(15, 140, "noise density (nV/√Hz)")
text(192, 22, "Spectrum", anchor="middle")

p = Plot(408, 645, (-4, 3), (1, 3))
p.ticks([(1e-4, "0.0001"), (1e-2, "0.01"), (1, "1"), (100, "100")], [10, 100, 1000])
floor = sqrt(2 * log(2) * FLICKER)
p.curve(lambda t: sqrt(WHITE / (2 * t)), 1e-4, 0.5, BLUE, 1.5, "7 4")
p.curve(lambda t: floor, 1e-4, 1e3, GREEN, 1.5, "2 3")
p.curve(lambda t: sqrt(2 * pi ** 2 / 3 * DRIFT * t), 1.6, 1e3, RED, 1.5, "9 3 2 3")
p.curve(allan, 1e-4, 1e3, INK, 2.2)
text(p.x(0.0016), p.y(210), "white:")
text(p.x(0.0016), p.y(210) + 17, "averaging helps")
text(p.x(0.00015), p.y(floor) + 18, "flicker floor", GREEN)
text(p.x(9), p.y(floor) - 40, "drift", RED, "end")
text(p.x(0.00055), p.y(16), "white alone", BLUE)
text(526, 284, "averaging time (s)", anchor="middle")
vtext(364, 140, "uncertainty (nV)")
text(526, 22, "What averaging achieves", anchor="middle")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">\n')
Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")
