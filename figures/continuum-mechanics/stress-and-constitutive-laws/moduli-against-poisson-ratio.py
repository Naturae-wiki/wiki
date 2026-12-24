"""Shear, bulk and longitudinal moduli of an isotropic solid, divided by Young's modulus Y.

G/Y = 1/(2(1 + nu)), K/Y = 1/(3(1 - 2 nu)), M/Y = (1 - nu)/((1 + nu)(1 - 2 nu)), drawn against
Poisson's ratio nu over the range -1 < nu < 1/2 allowed by stability.
Used by content/continuum-mechanics/stress-and-constitutive-laws/elastic-moduli.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/moduli-against-poisson-ratio.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, TOP = 660, 350, 3.0


def g(nu):
    return 1 / (2 * (1 + nu))


def k(nu):
    return 1 / (3 * (1 - 2 * nu))


def m(nu):
    return (1 - nu) / ((1 + nu) * (1 - 2 * nu))


def X(nu):
    return 70 + (nu + 1) * 360


def Y(r):
    return 285 - 82 * r


def curve(f):
    pts = [-1 + 0.0125 * i for i in range(1, 120)]
    return " ".join(f"{X(v):.1f},{Y(f(v)):.1f}" for v in pts if f(v) <= TOP)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">',
     f'<path d="M{X(-1)} {Y(TOP):.0f}V{Y(0)}H{X(.5)}V{Y(TOP):.0f}"/>',
     f'<path d="M{X(.29):.1f} {Y(0)}V{Y(TOP):.0f}" stroke-dasharray="2 4"/>',
     '<path d="' + "".join(f"M{X(v / 4):.0f} {Y(0)}v5" for v in range(-4, 3))
     + "".join(f"M{X(-1)} {Y(r):.0f}h-5" for r in range(4)) + '"/>']
for f, c, d in ((m, GREEN, "2 4"), (g, BLUE, ""), (k, RED, "8 4")):
    dash = f' stroke-dasharray="{d}"' if d else ""
    o.append(f'<polyline points="{curve(f)}" stroke="{c}" stroke-width="2.5"{dash}/>')
o.append("</g>")
for f, c in ((g, BLUE), (k, RED), (m, GREEN)):
    o.append(f'<circle cx="{X(.29):.1f}" cy="{Y(f(.29)):.1f}" r="4" fill="{c}"/>')
o.append(f'<text x="{X(-.4):.0f}" y="{Y(1.5):.0f}" fill="{GREEN}">longitudinal, M / Y (dotted)</text>'
         f'<text x="{X(-.16):.0f}" y="{Y(.64):.0f}" fill="{BLUE}">shear, G / Y (solid)</text>'
         f'<text x="{X(-.72):.0f}" y="{Y(.26):.0f}" fill="{RED}">bulk, K / Y (dashed)</text>'
         f'<text x="{X(.27):.0f}" y="{Y(2.6):.0f}" text-anchor="end">steel, 0.29</text>')
o.append('<g text-anchor="middle">' + "".join(
    f'<text x="{X(v / 4):.0f}" y="{Y(0) + 21}">{f"{v / 4:g}".replace("-", "−")}</text>' for v in range(-4, 3))
    + f'<text x="{X(-.25):.0f}" y="{Y(0) + 46}">Poisson’s ratio</text></g>')
o.append('<g text-anchor="end">' + "".join(
    f'<text x="{X(-1) - 10}" y="{Y(r) + 4.5:.1f}">{r}</text>' for r in range(4)) + "</g>")
o.append(f'<text x="24" y="20">modulus divided by Young’s modulus</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
