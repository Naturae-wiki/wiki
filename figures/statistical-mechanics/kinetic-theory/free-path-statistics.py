"""Free paths in a hard-sphere gas at equilibrium.

Left: probability that a molecule travels a distance x without a collision, exp(-x/lambda).
Right: mean free path of a molecule of given speed v, relative to the overall mean free path:
v / nu(v) with nu(v) the collision rate averaged over the Maxwell distribution of partners.
Used by content/statistical-mechanics/kinetic-theory/mean-free-path.md.

Run: python figures/statistical-mechanics/kinetic-theory/free-path-statistics.py
"""
from math import erf, exp, log, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


class Plot:
    """One pair of axes: maps data to pixels and collects SVG elements."""

    def __init__(self, box, xr, yr):
        self.x0, self.y0, self.x1, self.y1 = box  # left, bottom, right, top in pixels
        self.xr, self.yr = xr, yr
        self.out = [f'<path d="M{self.x0} {self.y1}V{self.y0}H{self.x1}" fill="none" stroke="{INK}"/>']

    def px(self, x):
        return self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.x1 - self.x0)

    def py(self, y):
        return self.y0 - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.y0 - self.y1)

    def text(self, x, y, s, anchor="start", color=INK, extra=""):
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')

    def ticks(self, xs, ys, xlabel, ylabel):
        for v, s in xs:
            self.out.append(f'<path d="M{self.px(v):.1f} {self.y0}v4" stroke="{INK}"/>')
            self.text(self.px(v), self.y0 + 17, s, "middle")
        for v, s in ys:
            self.out.append(f'<path d="M{self.x0} {self.py(v):.1f}h-4" stroke="{INK}"/>')
            self.text(self.x0 - 7, self.py(v) + 4, s, "end")
        self.text((self.x0 + self.x1) / 2, self.y0 + 36, xlabel, "middle")
        x, y = self.x0 - 38, (self.y0 + self.y1) / 2
        self.out.append(f'<text transform="translate({x} {y:.0f}) rotate(-90)" text-anchor="middle">{ylabel}</text>')

    def line(self, pts, color=INK, dash="", width=2):
        p = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in pts)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')

    def key(self, x, y, s, color, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<path d="M{x} {y}h26" stroke="{color}" stroke-width="2"{d}/>')
        self.text(x + 32, y + 4, s, color=color)


def save(plots, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">')
    body = "\n".join(e for p in plots for e in p.out)
    Path(__file__).with_suffix(".svg").write_text(f"{head}\n{body}\n</svg>\n", encoding="utf-8")


def rate(s):
    """Collision rate in units of n sigma v_p, for a molecule of speed s = v / v_p."""
    return exp(-s * s) / sqrt(pi) + (s + 1 / (2 * s)) * erf(s)


def rel_path(s):
    """Mean free path at speed s over the mean free path 1 / (sqrt(2) n sigma)."""
    return sqrt(2) * s / rate(s)


a = Plot((58, 250, 320, 24), (0, 5), (0, 1))
a.ticks([(v, str(v)) for v in range(6)], [(y / 4, f"{y / 4:g}") for y in range(5)],
        'distance x / λ', "probability of no collision")
a.line([(i / 20, exp(-i / 20)) for i in range(101)], INK)
for x, c, d, s in ((log(2), BLUE, "2 3", "median 0.693 λ: 1/2"), (1, RED, "7 4", "mean λ: 1/e = 0.368"),
                   (3, GREEN, "5 2 1 2", "3 λ: 0.050")):
    a.line([(0, exp(-x)), (x, exp(-x)), (x, 0)], c, d, 1.4)
    a.out.append(f'<circle cx="{a.px(x):.1f}" cy="{a.py(exp(-x)):.1f}" r="4" fill="{c}"/>')
    a.text(a.px(x) + 8, a.py(exp(-x)) - 7, s, color=c)

b = Plot((398, 250, 650, 24), (0, 4), (0, 1.6))
b.ticks([(v, str(v)) for v in range(5)], [(y, f"{y:g}") for y in (0, 0.5, 1, 1.5)],
        'speed v / vₚ', 'λ(v) / λ')
b.line([(0, sqrt(2)), (4, sqrt(2))], RED, "7 4", 1.4)
b.line([(0, 1), (4, 1)], INK, "2 3", 1)
b.line([(0, 0)] + [(i / 20, rel_path(i / 20)) for i in range(1, 81)], BLUE)
b.line([(i / 20, 4 / sqrt(pi) * (i / 20)**2 * exp(-(i / 20)**2)) for i in range(81)], GREEN, "5 2 1 2", 1.4)
b.text(404, b.py(sqrt(2)) - 6, "√2: targets at rest", color=RED)
b.text(b.px(2.4), b.py(1.17), "free path", color=BLUE)
b.text(b.px(1.85), b.py(0.45), "speed distribution", color=GREEN)
save([a, b], 660, 296)
