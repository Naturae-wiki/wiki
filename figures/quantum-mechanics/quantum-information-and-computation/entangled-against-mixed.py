"""Entangled pair against a classically correlated pair.

Left: joint probabilities of the results when both qubits are measured along z, or both along x,
for (|00> + |11>)/sqrt(2) and for the equal mixture of |00> and |11>. Right: mean product of the
two results when both are measured along an axis at angle theta from z in the xz plane.
All values are computed from the density matrices.
Used by content/quantum-mechanics/quantum-information-and-computation/entanglement.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/entangled-against-mixed.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color, dash="", width=2):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def rect(x, y, w, h, color=INK, fill="white", dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'stroke="{color}"{style}/>')


def axes(x0, x1, y0, y1, xticks, yticks, fx, fy):
    """Frame of a plot: x0..x1 and y0 (bottom)..y1 (top) in pixels, with labelled ticks."""
    path(f"M{x0} {y1}V{y0}H{x1}")
    for v in xticks:
        path(f"M{fx(v):.1f} {y0}v4")
        text(fx(v), y0 + 17, f"{v:g}")
    for v in yticks:
        path(f"M{x0} {fy(v):.1f}h-4")
        text(x0 - 7, fy(v) + 4, f"{v:g}", "end")


def save():
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


s = 1 / sqrt(2)
SOURCES = {"entangled": [(1, (s, 0, 0, s))], "mixture": [(0.5, (1, 0, 0, 0)), (0.5, (0, 0, 0, 1))]}


def joint(source, theta):
    """2 x 2 table of probabilities, results +1 and -1, both axes at angle theta from z."""
    kets = ((cos(theta / 2), sin(theta / 2)), (-sin(theta / 2), cos(theta / 2)))
    return [[sum(p * sum(a[i] * b[j] * psi[2 * i + j] for i in (0, 1) for j in (0, 1)) ** 2
                 for p, psi in SOURCES[source]) for b in kets] for a in kets]


def mean_product(source, theta):
    t = joint(source, theta)
    return t[0][0] + t[1][1] - t[0][1] - t[1][0]


C = 38  # cell size of the tables
for x, name, theta in ((110, "both along z", 0), (232, "both along x", pi / 2)):
    text(x + C, 20, name)
    for y, source, color in ((54, "entangled", BLUE), (188, "mixture", RED)):
        table = joint(source, theta)
        for i in (0, 1):
            text(x - 9, y + C * i + 23, "+−"[i], "end")
            text(x + C * i + 19, y - 7, "+−"[i])
            for j in (0, 1):
                p = table[i][j]
                fill = "#d5cbb8" if p > 0.4 else "#ece6dc" if p > 0.1 else "white"
                rect(x + C * j, y + C * i, C, C, color, fill)
                text(x + C * j + 19, y + C * i + 23, "½" if p > 0.4 else "¼" if p > 0.1 else "0")
text(14, 88, "entangled", "start", BLUE)
text(14, 104, "pair", "start", BLUE)
text(14, 222, "random", "start", RED)
text(14, 238, "mixture", "start", RED)
text(200, 296, "rows: result on A; columns: result on B")


def fx(deg):
    return 400 + deg / 180 * 255


def fy(v):
    return 262 - v / 1.2 * 226


axes(400, 655, 262, 36, (0, 45, 90, 135, 180), (0, 0.5, 1), fx, fy)
for source, color, dash in (("entangled", BLUE, ""), ("mixture", RED, "7 4")):
    curve([(fx(d), fy(mean_product(source, d * pi / 180))) for d in range(0, 181, 4)], color, dash)
text(fx(90), fy(1) - 9, "entangled pair", color=BLUE)
text(fx(90), fy(0.42), "mixture: cos² θ", color=RED)
text(fx(90), 300, "angle θ of both axes from z (degrees)")
vtext(364, 149, "mean product of the results")
save()
