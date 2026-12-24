"""Langmuir isotherms from the grand canonical ensemble: argon-like atoms on independent sites.

Mean occupation theta = p / (p + p0), p0 = (kT / lambda^3) exp(-e_b / kT), binding energy 0.12 eV,
against gas pressure on a logarithmic scale, for three temperatures.
Used by content/statistical-mechanics/canonical-and-grand-canonical-ensembles/grand-canonical-ensemble.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/langmuir-isotherms.py
"""
from math import exp, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 600, 320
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

K, HP, EV, U = 1.380649e-23, 6.62607015e-34, 1.602176634e-19, 1.66053907e-27  # SI (CODATA)
MASS, BIND = 39.948 * U, 0.12 * EV
CURVES = [(80, BLUE, "", "circle"), (100, INK, "8 4", "square"), (120, RED, "2 4", "triangle")]


def p_half(t):
    """Pressure (Pa) at which half of the sites are filled at temperature t (K)."""
    lam = HP / sqrt(2 * pi * MASS * K * t)
    return K * t / lam**3 * exp(-BIND / (K * t))


def theta(logp, t):
    return 1 / (1 + p_half(t) / 10**logp)


SUP = {1: "10", 2: "10²", 3: "10³", 4: "10⁴", 5: "10⁵", 6: "10⁶"}
box = Plot(62, 580, 262, 22, 1, 6, 0, 1)
box.xticks(list(SUP.items()))
box.yticks([(i / 4, f"{i / 4:.2f}") for i in range(5)])
box.titles("gas pressure p (Pa), logarithmic scale", "mean occupation of a site θ", 46)
line([box.xy(1, 0.5), box.xy(6, 0.5)], dash="1 4", width=1)
for t, color, dash, kind in CURVES:
    box.curve(lambda q: theta(q, t), 1, 6, color, dash)
    x, y = box.xy(log10(p_half(t)), 0.5)
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{color}"/>')
    else:
        out.append(f'<polygon points="{x:.1f},{y - 6:.1f} {x - 5.5:.1f},{y + 4:.1f} {x + 5.5:.1f},{y + 4:.1f}" fill="{color}"/>')
text(*box.xy(2.85, 0.60), "80 K", BLUE, "end")
text(*box.xy(4.55, 0.60), "100 K", INK, "end")
text(*box.xy(5.62, 0.22), "120 K", RED)
text(*box.xy(1.05, 0.53), "half filled: markers")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
