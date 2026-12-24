"""Maxwell-Boltzmann distribution: one velocity component, and speeds in a gas and in a beam.

Left: probability density of the component v_x at 300 K for nitrogen and helium, Gaussians of
standard deviation sqrt(kT/m). Right: speeds of nitrogen at 300 K inside the gas (v^2 times the
Boltzmann factor) and among the molecules that leave through a small hole (v^3 times it).
Used by content/statistical-mechanics/kinetic-theory/maxwell-boltzmann-distribution.md.

Run: python figures/statistical-mechanics/kinetic-theory/velocity-and-beam-distributions.py
"""
from math import exp, pi, sqrt
from pathlib import Path

K_B, U = 1.380649e-23, 1.66053907e-27
T = 300.0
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


def sigma(mass):
    """Standard deviation of one velocity component, for a mass in atomic mass units."""
    return sqrt(K_B * T / (mass * U))


S_N2, S_HE = sigma(28.0134), sigma(4.0026)
VP = sqrt(2) * S_N2


def gauss(v, s):
    return exp(-v * v / (2 * s * s)) / (sqrt(2 * pi) * s)


def gas(v):
    x = v / VP
    return 4 / sqrt(pi) * x**2 * exp(-x * x) / VP


def beam(v):
    x = v / VP
    return 2 * x**3 * exp(-x * x) / VP


a = Plot((58, 250, 320, 24), (-2400, 2400), (0, 1.5))
a.ticks([(v, str(v).replace("-", "−")) for v in range(-2000, 2001, 1000)],
        [(y, f"{y:g}") for y in (0, 0.5, 1, 1.5)],
        'velocity component vₓ (m/s)',
        "probability density (10⁻³ s/m)")
grid = range(-2400, 2401, 60)
a.line([(v, 1e3 * gauss(v, S_N2)) for v in grid], BLUE)
a.line([(v, 1e3 * gauss(v, S_HE)) for v in grid], RED, "7 4")
a.key(222, 40, "nitrogen", BLUE)
a.key(222, 60, "helium", RED, "7 4")

b = Plot((398, 250, 640, 24), (0, 1600), (0, 2.2))
b.ticks([(v, str(v)) for v in range(0, 1601, 400)], [(y, f"{y:g}") for y in (0, 0.5, 1, 1.5, 2)],
        'speed v (m/s)', "probability density (10⁻³ s/m)")
grid = range(0, 1601, 25)
b.line([(v, 1e3 * gas(v)) for v in grid], BLUE)
b.line([(v, 1e3 * beam(v)) for v in grid], GREEN, "7 4")
for v, f, c, d in ((2 / sqrt(pi) * VP, gas, BLUE, ""), (3 * sqrt(pi) / 4 * VP, beam, GREEN, "3 3")):
    b.line([(v, 0), (v, 1e3 * f(v))], c, d or "1 0", 1.2)
    y = 226 if f is gas else 206
    b.out.append(f'<rect x="{b.px(v) - (30 if f is gas else -4):.1f}" y="{y - 11}" width="26" height="15" fill="#fff"/>')
    b.text(b.px(v) + (-5 if f is gas else 5), y, f"{v:.0f}", "end" if f is gas else "start", c)
b.key(536, 40, "in the gas", BLUE)
b.key(536, 60, "in a beam", GREEN, "7 4")
save([a, b], 660, 296)
