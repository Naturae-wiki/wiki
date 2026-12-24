"""Equipartition for a quadratic energy, and its quantum failure.

Left: distribution of position in a stiff and a soft spring (stiffness ratio 4) at the same
temperature. Right: thermal energy of a quantum harmonic oscillator above its ground state in
units of kT, and its heat capacity in units of k, against kT / (hbar omega).
Used by content/statistical-mechanics/canonical-and-grand-canonical-ensembles/equipartition-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/equipartition-and-freezing.py
"""
from math import exp, pi, sqrt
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

left = Plot(50, 320, 250, 25, -3, 3, 0, 0.88)
left.xticks([(i, str(i).replace("-", "−")) for i in range(-3, 4)])
left.yticks([(0, "0"), (0.4, "0.4"), (0.8, "0.8")])
left.titles("position x / √(kT/κ)", "probability density", 34)
for ratio, color, dash in ((4, RED, "8 4"), (1, BLUE, "")):
    left.curve(lambda x: sqrt(ratio / (2 * pi)) * exp(-ratio * x * x / 2), -3, 3, color, dash, 100)
text(*left.xy(0.55, 0.66), "stiff spring, 4κ", RED)
text(*left.xy(1.15, 0.27), "soft spring, κ", BLUE)
text(*left.xy(0.7, 0.80), "same mean energy", INK)


def energy(t):
    """Mean energy above the ground state over kT, at t = kT / (hbar omega)."""
    return 1 / (t * (exp(1 / t) - 1))


def heat(t):
    """Heat capacity over k."""
    return exp(1 / t) / (t * (exp(1 / t) - 1))**2


right = Plot(405, 665, 250, 25, 0, 3, 0, 1.1)
right.xticks([(i, str(i)) for i in range(4)])
right.yticks([(i / 4, f"{i / 4:.2f}") for i in range(5)])
right.titles("kT / ħω", "ratio to the classical value", 42)
line([right.xy(0, 1), right.xy(3, 1)], dash="2 4", width=1)
right.curve(heat, 0.02, 3, GREEN, "8 4", 100)
right.curve(energy, 0.02, 3, INK, "", 100)
text(*right.xy(0.05, 1.04), "classical equipartition")
text(*right.xy(1.15, 0.85), "heat capacity", GREEN)
text(*right.xy(1.2, 0.52), "energy above the")
text(*right.xy(1.2, 0.45), "ground state")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
