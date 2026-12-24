"""Relative fluctuations shrink as the system grows.

Left: canonical energy distribution of a monatomic ideal gas of N atoms (gamma distribution of
shape 3N/2), drawn against E/U and scaled to its maximum. Right: relative fluctuation of the
number of molecules in an open cube of side L: ideal gas (300 K, 1 atm) and liquid water (25 C).
Used by content/statistical-mechanics/canonical-and-grand-canonical-ensembles/fluctuations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/energy-and-number-fluctuations.py
"""
from math import exp, log, log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(points, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>')


class Plot:
    """Axes box: data ranges (a, b) and (c, d) mapped on pixels x0..x1 and y0 (bottom)..y1 (top)."""

    def __init__(self, x0, x1, y0, y1, a, b, c, d):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.a, self.b, self.c, self.d = a, b, c, d
        line([(x0, y1), (x0, y0), (x1, y0)], width=1)

    def xy(self, x, y):
        return (self.x0 + (x - self.a) / (self.b - self.a) * (self.x1 - self.x0),
                self.y0 - (y - self.c) / (self.d - self.c) * (self.y0 - self.y1))

    def curve(self, f, lo, hi, color=INK, dash="", n=80, width=2):
        xs = [lo + (hi - lo) * i / n for i in range(n + 1)]
        line([self.xy(x, f(x)) for x in xs], color, dash, width)

    def xticks(self, ticks):
        for x, label in ticks:
            px = self.xy(x, self.c)[0]
            line([(px, self.y0), (px, self.y0 + 4)], width=1)
            text(px, self.y0 + 17, label, anchor="middle")

    def yticks(self, ticks):
        for y, label in ticks:
            py = self.xy(self.a, y)[1]
            line([(self.x0 - 4, py), (self.x0, py)], width=1)
            text(self.x0 - 7, py + 4, label, anchor="end")

    def titles(self, xlabel, ylabel, dx=40):
        text((self.x0 + self.x1) / 2, self.y0 + 37, xlabel, anchor="middle")
        x, y = self.x0 - dx, (self.y0 + self.y1) / 2
        text(x, y, ylabel, anchor="middle", extra=f' transform="rotate(-90 {x:.1f} {y:.1f})"')

K = 1.380649e-23
N_GAS = 101325 / (K * 300)              # molecules per cubic metre
KAPPA_W, T_W = 4.52e-10, 298.15         # water: isothermal compressibility (1/Pa), temperature (K)


def weight(x, n):
    """P(E)/P_max at E = x U: E^(a-1) exp(-E/kT) with a = 3n/2 and U = a kT."""
    a = 1.5 * n
    top = (a - 1) / a
    return exp((a - 1) * log(x / top) - a * (x - top))


left = Plot(50, 320, 250, 25, 0, 2, 0, 1.05)
left.xticks([(0, "0"), (0.5, "0.5"), (1, "1"), (1.5, "1.5"), (2, "2")])
left.yticks([(0, "0"), (0.5, "0.5"), (1, "1")])
left.titles("energy / mean energy, E / U", "probability density (scaled)", 34)
left.curve(lambda x: weight(x, 10), 0.01, 2, BLUE, "2 4", 90)
left.curve(lambda x: weight(x, 100), 0.6, 1.5, RED, "8 4", 90)
left.curve(lambda x: weight(x, 1000), 0.88, 1.12, INK, "", 160)
text(*left.xy(1.36, 0.50), "N = 10", BLUE)
text(*left.xy(1.17, 0.80), "N = 100", RED)
text(*left.xy(1.07, 0.96), "N = 1000")

right = Plot(425, 665, 250, 25, -8, -2, -13, 0)
right.xticks([(-8, "10 nm"), (-6, "1 µm"), (-4, "0.1 mm"), (-2, "1 cm")])
right.yticks([(0, "1"), (-3, "10⁻³"), (-6, "10⁻⁶"), (-9, "10⁻⁹"), (-12, "10⁻¹²")])
right.titles("side of the cube L", "ΔN / N", 48)
right.curve(lambda q: -0.5 * log10(N_GAS * 10**(3 * q)), -8, -2, RED, "8 4", 1)
right.curve(lambda q: 0.5 * log10(K * T_W * KAPPA_W / 10**(3 * q)), -8, -2, BLUE, "", 1)
text(*right.xy(-5.2, -3.6), "gas", RED)
text(*right.xy(-6.3, -6.6), "water", BLUE, "end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
