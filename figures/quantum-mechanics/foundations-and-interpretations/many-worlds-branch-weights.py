"""Branch weights in repeated spin measurements with p(up) = 0.8.

Left: tree of three measurements; line width proportional to the weight. Right: for 100 measurements,
the share of branches (count) and the share of weight at each frequency of "up".
Used by content/quantum-mechanics/foundations-and-interpretations/many-worlds-interpretation.md.
Run: python figures/quantum-mechanics/foundations-and-interpretations/many-worlds-branch-weights.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", size=12, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra=""):
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="none"{extra}/>')

from math import comb  # noqa: E402

P = 0.8

# --- Left: the tree. The upper line of each fork is "up". ---
text(160, 20, "Three measurements, eight branches", extra=' font-weight="bold"')


def grow(x, y, depth, weight, label):
    if depth == 3:
        text(x + 8, y + 4, f"{label}  {weight:.3f}", anchor="start", size=11)
        return
    half = 128 / 2 ** (depth + 1)
    for sign, p, color, name in ((-1, P, BLUE, "↑"), (1, 1 - P, RED, "↓")):
        y2 = y + sign * half
        path(f"M{x} {y:.1f}L{x + 72} {y2:.1f}", color, round(max(9 * weight * p, 0.7), 2),
             "" if sign < 0 else ' stroke-dasharray="5 2"')
        grow(x + 72, y2, depth + 1, weight * p, label + name)


grow(14, 160, 0, 1.0, "")
text(160, 296, "line width: weight; solid ↑, dashed ↓", size=11)

# --- Right: count against weight for N = 100 ---
N = 100
X, Y = (lambda f: 390 + f * 265), (lambda v: 258 - v / 0.11 * 210)
text(522, 20, "One hundred measurements", extra=' font-weight="bold"')
path(f"M{X(0)} {Y(0.105):.1f}V{Y(0)}H{X(1):.1f}")
for i in range(6):
    path(f"M{X(i / 5):.1f} {Y(0)}v4")
    text(X(i / 5), Y(0) + 18, f"{i / 5:.1f}")
for v in (0, 0.05, 0.1):
    path(f"M{X(0)} {Y(v):.1f}h-4")
    text(X(0) - 8, Y(v) + 4, f"{v:g}", anchor="end")
text(522, 296, "fraction of ↑ results in the branch")
text(0, 0, "share of the total", extra=' transform="translate(346 150) rotate(-90)"')
for p, color, dash, lo, hi in ((0.5, RED, ' stroke-dasharray="5 3"', 30, 70), (P, BLUE, "", 60, 98)):
    path("M" + "L".join(f"{X(k / N):.1f} {Y(comb(N, k) * p**k * (1 - p)**(N - k)):.1f}"
                        for k in range(lo, hi + 1)), color, 2, dash)
text(X(0.44), Y(0.07), "number of", RED, "end")
text(X(0.44), Y(0.07) + 15, "branches", RED, "end")
text(X(0.81), Y(0.103) - 3, "weight", BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
