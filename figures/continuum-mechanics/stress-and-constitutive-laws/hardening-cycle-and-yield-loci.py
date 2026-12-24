"""Plastic loading cycle with linear hardening, and the Tresca and von Mises limits in plane stress.

Left: Y = 200 GPa, yield stress 250 MPa, hardening modulus H = 10 GPa; loaded to 1.6 % strain,
unloaded and reloaded to 2.3 %. Right: limits for principal stresses (s1, s2, 0) over the yield stress.
Used by content/continuum-mechanics/stress-and-constitutive-laws/plasticity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/hardening-cycle-and-yield-loci.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 340
YM, SY, HM = 200e3, 250.0, 10e3  # MPa


def stress(e):
    """Stress on first loading at total strain e."""
    return YM * e if e < SY / YM else SY + YM * HM / (YM + HM) * (e - SY / YM)


def X(e):
    return 60 + 100 * 100 * e  # 100 px per 1 % strain


def Y(s):
    return 280 - 0.47 * s


def U(s):
    return 485 + 88 * s


def V(s):
    return 165 - 88 * s


def poly(pts, c, extra="", tag="polyline"):
    return (f'<{tag} fill="none" stroke="{c}" stroke-width="2.5" {extra} points="'
            + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')


E1, E2 = 0.016, 0.023
S1 = stress(E1)
EP = E1 - S1 / YM
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<path fill="none" stroke="{INK}" d="M60 45V280H312'
     + "".join(f"M{X(i / 100):.0f} 280v5" for i in range(3))
     + "".join(f"M60 {Y(s):.0f}h-5" for s in range(0, 500, 100))
     + f'M{U(-1.35):.0f} {V(0):.0f}H{U(1.35):.0f}M{U(0):.0f} {V(1.35):.0f}V{V(-1.35):.0f}'
     + "".join(f"M{U(i)} {V(0)}v5M{U(0)} {V(i)}h-5" for i in (-1, 1)) + '"/>',
     poly([(X(e), Y(stress(e))) for e in (0, SY / YM, E2)], BLUE),
     poly([(X(EP), Y(0)), (X(E1), Y(S1))], RED, 'stroke-dasharray="7 4"'),
     f'<path fill="none" stroke="{INK}" stroke-dasharray="2 3" d="M60 {Y(SY):.0f}H{X(.012):.0f}'
     f'M{X(E1):.0f} {Y(S1):.0f}V280"/>',
     f'<circle cx="{X(E1):.1f}" cy="{Y(S1):.1f}" r="4" fill="{RED}"/>']
# von Mises: principal stresses along the axes of the ellipse, semi-axes sqrt2 and sqrt(2/3)
ell = []
for i in range(60):
    a, b = sqrt(2) * cos(pi * i / 30), sqrt(2 / 3) * sin(pi * i / 30)
    ell.append((U((a - b) / sqrt(2)), V((a + b) / sqrt(2))))
o.append(poly(ell, BLUE, tag="polygon"))
o.append(poly([(U(a), V(b)) for a, b in ((1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1))], RED,
              'stroke-dasharray="7 4"', "polygon"))
o.append(f'<path stroke="{INK}" stroke-dasharray="2 3" d="M{U(0)} {V(0)}L{U(.75):.0f} {V(-.75):.0f}"/>')
for k, c in ((.5, RED), (1 / sqrt(3), BLUE)):
    o.append(f'<circle cx="{U(k):.1f}" cy="{V(-k):.1f}" r="4" fill="{c}"/>')
sub = '<tspan dy="4" font-size="10">{}</tspan>'
for x, y, c, s in ((22, 28, INK, "stress (MPa)"), (86, 178, INK, "first yield, 250"),
                   (150, 74, INK, "yields again here"), (112, 240, RED, "unload,"),
                   (112, 257, RED, "reload"), (383, 36, BLUE, "von Mises (solid)"),
                   (520, 36, RED, "Tresca (dashed)"), (552, 247, INK, "pure shear")):
    o.append(f'<text x="{x}" y="{y}" fill="{c}">{s}</text>')
o.append('<g text-anchor="end">' + "".join(
    f'<text x="51" y="{Y(s) + 4.5:.0f}">{s}</text>' for s in range(0, 500, 100)) + "</g>")
o.append('<g text-anchor="middle">' + "".join(
    f'<text x="{X(i / 100):.0f}" y="301">{i}</text>' for i in range(3))
    + '<text x="180" y="325">strain (%)</text>'
    + f'<text x="{U(1) + 12}" y="{V(0) + 20}">1</text><text x="{U(0) - 14}" y="{V(1) - 4}">1</text>'
    + f'<text x="{U(1.25):.0f}" y="{V(0) - 8}">σ{sub.format(1)}</text>'
    + f'<text x="{U(0) + 16}" y="{V(1.22):.0f}">σ{sub.format(2)}</text>'
    + '<text x="485" y="325">stresses / yield stress</text></g>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
