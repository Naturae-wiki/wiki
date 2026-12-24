"""Conformal map of a grid, and scaling dimensions read from a critical Ising ring.

Left: a square grid and its image under x' = (x - b x^2) / (1 - 2 b.x + b^2 x^2), b = (0.25, 0).
Right: L * gap / (4 pi) for H = -sum(sz sz + sx) on a ring of L sites, from the closed forms
2 tan(pi/4L) and 8 sin(pi/2L), which agree with numerical diagonalization for L = 4, 8, 10, 12.
Used by content/quantum-field-theory/frontiers/conformal-field-theory.md.

Run: python figures/quantum-field-theory/frontiers/conformal-map-and-ising-gaps.py
"""
from math import pi, sin, tan
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 300
B = 0.25


def image(x, y):
    r2 = x * x + y * y
    d = 1 - 2 * B * x + B * B * r2
    return (x - B * r2) / d, y / d


def pix(x, y):
    return f"{140 + 78 * x:.1f},{160 - 78 * y:.1f}"


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g fill="none">']
grid = [i / 3 - 1 for i in range(7)]
flat = "".join(f"M{pix(g, -1)}L{pix(g, 1)}M{pix(-1, g)}L{pix(1, g)}" for g in grid)
out.append(f'<path d="{flat}" stroke="{BLUE}" stroke-dasharray="4 3" opacity="0.8"/>')
steps = [i / 12 - 1 for i in range(25)]
for g in grid:
    for line in ([(g, s) for s in steps], [(s, g) for s in steps]):
        out.append(f'<polyline points="{" ".join(pix(*image(*p)) for p in line)}" '
                   f'stroke="{RED}" stroke-width="1.6"/>')

X0, X1, Y0, Y1 = 395, 640, 250, 40


def gx(u):
    return X0 + u / 0.27 * (X1 - X0)


def gy(v):
    return Y0 - v / 1.15 * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{gx(k / 20):.1f} {Y0}v4" for k in range(6))
           + "".join(f"M{X0} {gy(v):.1f}h-4" for v in (0, .125, .5, 1)) + f'" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {gy(1):.1f}H{X1}M{X0} {gy(.125):.1f}H{X1}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append("</g>")
for L in (4, 6, 8, 10, 12, 16, 24, 48):
    s, e = L * 2 * tan(pi / 4 / L) / (4 * pi), L * 8 * sin(pi / 2 / L) / (4 * pi)
    out.append(f'<circle cx="{gx(1 / L):.1f}" cy="{gy(s):.1f}" r="4" fill="{RED}"/>')
    out.append(f'<rect x="{gx(1 / L) - 4:.1f}" y="{gy(e) - 4:.1f}" width="8" height="8" fill="{BLUE}"/>')
out.append(f'<text x="150" y="20" text-anchor="middle">grid (dashed) and conformal image (solid)</text>')
out.append('<g text-anchor="middle">')
for k in range(6):
    out.append(f'<text x="{gx(k / 20):.1f}" y="{Y0 + 18}">{k / 20:g}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}">1 / L</text>')
out.append(f'<text transform="translate(348 {(Y0 + Y1) / 2}) rotate(-90)">L × gap / 4π</text></g>')
out.append('<g text-anchor="end">')
for v, t in ((0, "0"), (.125, "1/8"), (.5, "0.5"), (1, "1")):
    out.append(f'<text x="{X0 - 8}" y="{gy(v) + 4:.1f}">{t}</text>')
out.append("</g>")
out.append(f'<text x="{gx(.10):.1f}" y="{gy(.80):.1f}" fill="{BLUE}">energy density ε</text>')
out.append(f'<text x="{gx(.10):.1f}" y="{gy(.22):.1f}" fill="{RED}">spin σ</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
