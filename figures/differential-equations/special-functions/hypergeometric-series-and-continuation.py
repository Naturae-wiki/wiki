"""The hypergeometric series against the function it defines.

(a) F(1,1;2;z) = -ln(1-z)/z on the real axis with the sums of the first 5 and 10 terms of its
series: they agree for |z| < 1 and separate beyond z = -1, although the function is smooth there.
(b) Three members of the family on 0 <= z < 1: a polynomial (a = -2), one with c - a - b > 0, finite
at z = 1, and one with c - a - b = 0, which diverges logarithmically at z = 1.
Used by content/differential-equations/special-functions/hypergeometric-functions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/hypergeometric-series-and-continuation.py
"""
from math import log, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
Y0, Y1 = 245, 42


def series(a, b, c, z, n):
    """Sum of the first n terms, built with the ratio of successive terms."""
    term, s = 1.0, 0.0
    for m in range(n):
        s += term
        term *= (a + m) * (b + m) / ((c + m) * (m + 1)) * z
    return s


def f112(z):
    return 1.0 if abs(z) < 1e-9 else -log(1 - z) / z


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(pts, color, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="2" {extra}/>'


def ax(z):
    return 45 + (z + 3) / 4.1 * 270


def ay(v):
    return Y0 - (v + 0.6) / 3.6 * (Y0 - Y1)


def bx(z):
    return 385 + z * 255


def by(v):
    return Y0 - (v + 0.8) / 3.6 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<rect x="{ax(-1):.1f}" y="{Y1}" width="{ax(1) - ax(-1):.1f}" height="{Y0 - Y1}" fill="{OCHRE}" fill-opacity="0.16"/>',
       f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M{ax(-3)} {Y1}V{Y0}H{ax(1.1):.1f}' + "".join(f"M{ax(z):.1f} {Y0}v4" for z in range(-3, 2))
           + "".join(f"M{ax(-3)} {ay(v):.1f}h-4" for v in range(4)) + '"/>')
out.append(f'<path d="M{ax(1):.1f} {Y1}V{Y0}" stroke-dasharray="3 3"/>')
grid = [-3 + i * 0.05 for i in range(80)]
curve = [(ax(z), ay(f112(z))) for z in grid[::2] + [0.92, 0.935] if ay(f112(z)) >= Y1]
out.append(poly(curve, INK))
for n, col, d in ((5, BLUE, 'stroke-dasharray="7 4"'), (10, RED, 'stroke-dasharray="2 4"')):
    pts = [(ax(z), ay(series(1, 1, 2, z, n))) for z in [-3 + i * 0.04 for i in range(98)]]
    out.append(poly([p for p in pts if Y1 <= p[1] <= Y0], col, d))
out.append(f'<path d="M{bx(0)} {Y1}V{Y0}H{bx(1.02):.1f}M{bx(0)} {by(0):.1f}H{bx(1)}' + "".join(f"M{bx(z):.1f} {Y0}v4" for z in (0, 0.25, 0.5, 0.75, 1))
           + "".join(f"M{bx(0)} {by(v):.1f}h-4" for v in range(3)) + '" stroke-width="1"/>')
out.append(f'<path d="M{bx(1)} {Y1}V{Y0}" stroke-dasharray="3 3"/>')
zs = [i / 25 for i in range(24)] + [0.95, 0.97, 0.985, 0.995, 0.998, 0.999]
half = [(bx(z), by(series(0.5, 0.5, 1, z, 6000))) for z in zs]
three = [(bx(z), by(series(1, 1, 3, z, 6000))) for z in zs] + [(bx(1), by(2))]
out.append(poly([p for p in half if p[1] >= Y1], RED))
out.append(poly(three, BLUE, 'stroke-dasharray="7 4"'))
out.append(poly([(bx(z / 25), by(series(-2, 3, 1, z / 25, 3))) for z in range(26)], GREEN, 'stroke-dasharray="2 4"'))
out.append("</g>")
out.append(f'<circle cx="{bx(1)}" cy="{by(2):.1f}" r="4.5" fill="{BLUE}"/><circle cx="{bx(1)}" cy="{by(1):.1f}" r="4.5" fill="{GREEN}"/>')
out.append(f'<text x="8" y="18">(a) {it("F")}(1, 1; 2; {it("z")}) and its series</text><text x="352" y="18">(b) three members of the family</text>')
for z in range(-3, 2):
    out.append(f'<text x="{ax(z) - (9 if z < 0 else 4):.1f}" y="{Y0 + 18}">{str(z).replace("-", "−")}</text>')
for v in range(4):
    out.append(f'<text x="{ax(-3) - 8}" y="{ay(v) + 4:.1f}" text-anchor="end">{v}</text>')
for v in range(3):
    out.append(f'<text x="{bx(0) - 8}" y="{by(v) + 4:.1f}" text-anchor="end">{v}</text>')
for z in (0, 0.25, 0.5, 0.75, 1):
    out.append(f'<text x="{bx(z) - (4 if z in (0, 1) else 12):.1f}" y="{Y0 + 18}">{z:g}</text>')
out.append(f'<text x="175" y="{Y0 + 37}">{it("z")}</text><text x="{bx(0.5) - 4:.1f}" y="{Y0 + 37}">{it("z")}</text>')
out.append(f'<text x="{ax(-2.95):.1f}" y="{ay(0.72):.1f}">function</text>')
out.append(f'<text x="{ax(-2.8):.1f}" y="{ay(2.4):.1f}" fill="{BLUE}">5 terms</text>')
out.append(f'<text x="{ax(-2.4):.1f}" y="{ay(-0.35):.1f}" fill="{RED}">10 terms</text>')
out.append(f'<text x="{ax(-0.62):.1f}" y="{Y1 + 15}">|{it("z")}| &lt; 1</text>')
out.append(f'<text x="{bx(0.97):.1f}" y="{by(2.55):.1f}" fill="{RED}" text-anchor="end">{it("F")}(½, ½; 1; {it("z")})</text>')
out.append(f'<text x="{bx(0.30):.1f}" y="{by(1.42):.1f}" fill="{BLUE}">{it("F")}(1, 1; 3; {it("z")})</text>')
out.append(f'<text x="{bx(0.33):.1f}" y="{by(0.28):.1f}" fill="{GREEN}">{it("F")}(−2, 3; 1; {it("z")})</text>')
out.append("</svg>")
assert abs(series(0.5, 0.5, 1, 0.25, 60) - 1.0731820) < 1e-6 and pi > 3
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
