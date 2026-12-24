"""Two non-interacting particles in the states n = 1 and n = 2 of a box of length L.

Left: probability density of their distance |x1 - x2| for distinguishable particles and for the
symmetric and antisymmetric combinations. Right: probability of finding both in the left half,
one in each half, or both in the right half.
Used by content/quantum-mechanics/identical-particles/symmetrization-postulate.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/identical-particles/two-particles-in-a-box.py
"""
from math import pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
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


CASES = [(0, "distinguishable", INK, "6 4"), (1, "symmetric", BLUE, ""), (-1, "antisymmetric", RED, "2 3")]
Y0, Y1, D_MAX = 250, 40, 4.2


def phi(n, x):
    """Box eigenfunction for L = 1."""
    return sqrt(2) * sin(n * pi * x)


def density(s, x, y):
    """Joint density of positions; s = +1, -1 for (anti)symmetric states, 0 for a plain product."""
    a, b = phi(1, x) * phi(2, y), phi(2, x) * phi(1, y)
    return a * a if s == 0 else (a + s * b) ** 2 / 2


def distance_density(s, d, n=200):
    """Density of the distance d = |x - y|, integrated by the midpoint rule."""
    dx = (1 - d) / n
    xs = [(i + 0.5) * dx for i in range(n)]
    return sum(density(s, x, x + d) + density(s, x + d, x) for x in xs) * dx


def px(d):
    return 55 + 270 * d


def py(v):
    return Y0 - (Y0 - Y1) * v / D_MAX


path(f"M55 {Y1}V{Y0}H325" + "".join(f"M{px(i / 4):.1f} {Y0}v4" for i in range(5))
     + "".join(f"M55 {py(v):.1f}h-4" for v in range(5)))
for i in range(5):
    text(px(i / 4), Y0 + 17, f"{i / 4:g}")
for v in range(5):
    text(47, py(v) + 4, v, "end")
text(190, Y0 + 38, f'distance |x₁ − x₂| / L')
vtext(18, 145, f'probability density × L')
for k, (s, name, color, dash) in enumerate(CASES):
    curve([(px(i / 50), py(distance_density(s, i / 50))) for i in range(51)], color, dash)
    path(f"M190 {50 + 18 * k}h28", color, 2, dash)
    text(224, 54 + 18 * k, name, "start", color)

# --- Right: bars ---
overlap = 4 / (3 * pi)  # integral of phi_1 phi_2 over the left half
path(f"M400 {Y1}V{Y0}H668" + "".join(f"M400 {Y0 - 42 * i}h-4" for i in range(6)))
for i in range(6):
    text(392, Y0 - 42 * i + 4, f"{i / 5:.1f}", "end")
vtext(364, 145, "probability")
for g, label in enumerate(("both left", "one in each half", "both right")):
    text(446 + 88 * g, Y0 + 17, label, "middle", INK, ' font-size="10.5"')
    for k, (s, name, color, dash) in enumerate(CASES):
        both = 0.25 + s * overlap**2
        p = 1 - 2 * both if g == 1 else both
        x, h = 409 + 88 * g + 25 * k, 210 * p
        path(f"M{x} {Y0}v{-h:.1f}h22v{h:.1f}", color, 1.8, dash, ("none", "#dbe5ec", "#f0dfdb")[k])
        text(x + 11, Y0 - h - 5, f"{p:.2f}", "middle", color, ' font-size="10"')
        if g == 1:
            text(x + 11, Y0 - 6, "DSA"[k], "middle", color)
text(534, Y0 + 38, "D distinguishable, S symmetric, A antisymmetric", "middle", INK, ' font-size="10.5"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
