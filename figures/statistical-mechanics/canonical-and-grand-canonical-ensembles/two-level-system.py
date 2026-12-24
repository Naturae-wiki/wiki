"""Two-level system in the canonical ensemble, energies 0 and eps, against kT / eps.

Left: probabilities of the two levels, 1/Z and exp(-eps/kT)/Z. Right: heat capacity in units of k,
with its Schottky maximum.
Used by content/statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/two-level-system.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300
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

T_MAX = 3.0


def p_upper(t):
    """Probability of the upper level at kT/eps = t."""
    return exp(-1 / t) / (1 + exp(-1 / t))


def heat(t):
    """Heat capacity C/k at kT/eps = t."""
    return p_upper(t) * (1 - p_upper(t)) / t**2


left = Plot(56, 310, 245, 25, 0, T_MAX, 0, 1)
left.xticks([(i, str(i)) for i in range(4)])
left.yticks([(i / 4, f"{i / 4:.2f}") for i in range(5)])
left.titles("kT / ε", "probability")
line([left.xy(0, 0.5), left.xy(T_MAX, 0.5)], dash="2 4", width=1)
left.curve(lambda t: 1 - p_upper(t), 0.02, T_MAX, BLUE)
left.curve(p_upper, 0.02, T_MAX, RED, "7 4")
text(*left.xy(0.95, 0.80), "lower level, energy 0", BLUE)
text(*left.xy(0.95, 0.15), "upper level, energy ε", RED)
text(*left.xy(0.08, 0.52), "1/2")

right = Plot(400, 645, 245, 25, 0, T_MAX, 0, 0.5)
right.xticks([(i, str(i)) for i in range(4)])
right.yticks([(i / 10, f"{i / 10:.1f}") for i in range(6)])
right.titles("kT / ε", "heat capacity C / k", 34)
right.curve(heat, 0.02, T_MAX, GREEN, n=120)
peak = max((i / 1000 for i in range(100, 1000)), key=heat)
x, y = right.xy(peak, heat(peak))
line([(x, y), (x, right.y0)], dash="3 3", width=1)
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{GREEN}"/>')
text(x + 10, y + 1, f"maximum {heat(peak):.2f} at {peak:.2f}")
text(*right.xy(1.35, 0.17), "∝ 1/T² at high T")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
