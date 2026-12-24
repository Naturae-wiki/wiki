"""Electron in a spherical box of radius 1 nm with an impenetrable wall.

Left: the effective potential hbar^2 l(l+1)/(2 m r^2) for l = 0, 1, 2 and the lowest level of
each l, drawn from the classical turning point to the wall. Right: the radial functions u(r) of
the same three states, normalized so that the integral of u^2 is 1; near the centre u ~ r^(l+1).
Used by content/quantum-mechanics/three-dimensional-problems/central-potentials.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/three-dimensional-problems/spherical-well-effective-potential.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 310
Y0, Y1 = 255, 30
UNIT = 0.0380998            # hbar^2 / (2 m R^2) in eV for an electron and R = 1 nm
ZEROS = (pi, 4.493409458, 5.763459197)   # first zeros of the spherical Bessel functions
STYLE = ((RED, ""), (BLUE, "7 4"), (GREEN, "2 4"))
E_MAX, U_MAX = 2.0, 1.8


def u(l, x):
    """Riccati-Bessel function x j_l(x); a series is used near zero."""
    if x < 0.3:
        return x ** (l + 1) / (1, 3, 15)[l] * (1 - x * x / (2 * (2 * l + 3)))
    return (sin(x), sin(x) / x - cos(x), (3 / x ** 2 - 1) * sin(x) - 3 * cos(x) / x)[l]


def norm(l, n=4000):
    return sqrt(sum(u(l, ZEROS[l] * (i + 0.5) / n) ** 2 for i in range(n)) / n)


def lx(r):
    return 58 + 235 * r


def ey(e):
    return Y0 - e / E_MAX * (Y0 - Y1)


def rx(r):
    return 390 + 235 * r


def uy(v):
    return Y0 - v / U_MAX * (Y0 - Y1)


def poly(pts, color, dash, w=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}/>'


def tag(x, y, s, color, w):
    return (f'<rect x="{x - 2}" y="{y - 11:.0f}" width="{w}" height="15" fill="white"/>'
            f'<text x="{x}" y="{y:.0f}" fill="{color}">{s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
for f in (lx, rx):
    out.append(f'<path d="M{f(0)} {Y1}V{Y0}H{f(1)}'
               + "".join(f"M{f(t / 4):.1f} {Y0}v4" for t in range(5)) + '"/>')
    out.append(f'<path d="M{f(1)} {Y1}V{Y0}" stroke-width="4"/>')
out.append('<path d="' + "".join(f"M{lx(0)} {ey(t / 2):.1f}h-4" for t in range(5))
           + "".join(f"M{rx(0)} {uy(t / 2):.1f}h-4" for t in range(4)) + '"/>')
for l, (c, d) in enumerate(STYLE):
    if l:
        lo = sqrt(UNIT * l * (l + 1) / E_MAX)
        out.append(poly([(lx(r), ey(UNIT * l * (l + 1) / r ** 2))
                         for r in (lo * (1 / lo) ** (i / 50) for i in range(51))], c, d))
    else:
        out.append(f'<path d="M{lx(0)} {Y0}H{lx(1)}" stroke="{c}" stroke-width="3"/>')
    e = UNIT * ZEROS[l] ** 2
    out.append(f'<path d="M{lx(sqrt(l * (l + 1)) / ZEROS[l]):.1f} {ey(e):.1f}H{lx(1)}" '
               f'stroke="{c}" stroke-width="1.5"/>')
    a = norm(l)
    out.append(poly([(rx(i / 60), uy(u(l, ZEROS[l] * i / 60) / a)) for i in range(61)], c, d))
out.append("</g>")
for l, (c, _) in enumerate(STYLE):
    e = UNIT * ZEROS[l] ** 2
    out.append(f'<rect x="{lx(1) - 96}" y="{ey(e) - 17:.1f}" width="90" height="14" fill="white"/>'
               f'<text x="{lx(1) - 8}" y="{ey(e) - 5:.1f}" text-anchor="end" fill="{c}">'
               f'ℓ = {l}: {e:.3f} eV</text>')
out.append(tag(100, 60, f'ℓ = 2', GREEN, 38))
out.append(tag(64, 100, f'ℓ = 1', BLUE, 0))
out.append(tag(424, 92, f'ℓ = 0', RED, 38))
out.append(tag(516, 45, f'ℓ = 1', BLUE, 38))
out.append(tag(584, 45, f'ℓ = 2', GREEN, 36))
out.append('<g text-anchor="middle">')
for f in (lx, rx):
    for t in range(5):
        out.append(f'<text x="{f(t / 4):.1f}" y="{Y0 + 18}">{t / 4:g}</text>')
    out.append(f'<text x="{f(0.5):.1f}" y="{Y0 + 40}">distance from the centre r (nm)</text>')
out.append(f'<text x="{lx(0.5):.1f}" y="16">effective potential and lowest levels</text>')
out.append(f'<text x="{rx(0.5):.1f}" y="16">radial functions of these states</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)">energy (eV)</text>')
out.append(f'<text transform="translate(348 {(Y0 + Y1) / 2:.0f}) rotate(-90)">u(r) '
           f'(1/√nm)</text></g>')
out.append('<g text-anchor="end">')
for t in range(5):
    out.append(f'<text x="{lx(0) - 7}" y="{ey(t / 2) + 4:.1f}">{t / 2:.1f}</text>')
for t in range(4):
    out.append(f'<text x="{rx(0) - 7}" y="{uy(t / 2) + 4:.1f}">{t / 2:.1f}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
