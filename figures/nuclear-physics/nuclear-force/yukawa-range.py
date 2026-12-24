"""Yukawa potentials of pion and omega-meson mass compared with the 1/r potential (same strength).
Left: |V| in units of g hbar c. Right: r |V| on a logarithmic scale, where each Yukawa potential
is a straight line whose slope is -1/range.
Used by content/nuclear-physics/nuclear-force/yukawa-potential.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/nuclear-force/yukawa-range.py
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 700, 330
HC = 197.327                                   # MeV fm
CURVES = [("massless", 0.0, INK, "2 4"), ("pion, 138 MeV", 138.04, RED, ""), ("omega, 783 MeV", 782.7, BLUE, "7 4")]
Y0, Y1 = 262, 40
XA, XB, XC, XD, RMAX, VMAX = 54, 336, 410, 690, 5.0, 2.0


def path(pts):
    return "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts)


def y(v):
    return Y0 - v / VMAX * (Y0 - Y1)


def ylog(v):
    return Y0 - (log10(v) + 3) / 3 * (Y0 - Y1 - 20)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
o.append(f'<g fill="none" stroke="{INK}">')
for a, b in ((XA, XB), (XC, XD)):
    o.append(f'<path d="M{a} {Y1}V{Y0}H{b}' + "".join(f"M{a + r / RMAX * (b - a):.1f} {Y0}v4" for r in range(6)) + '"/>')
o.append('<path d="' + "".join(f"M{XA} {y(v):.1f}h-4" for v in (0, 0.5, 1, 1.5, 2))
         + "".join(f"M{XC} {ylog(10.0 ** n):.1f}h-4" for n in range(-3, 1)) + '"/>')
for name, m, col, dash in CURVES:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = []
    for i in range(8, 201):
        r = i / 40
        v = exp(-m * r / HC) / r
        if v <= VMAX and (i % 4 == 0 or r < 1):
            pts.append((XA + r / RMAX * (XB - XA), y(v)))
    o.append(f'<path d="{path(pts)}" stroke="{col}" stroke-width="2.2"{d}/>')
    end = RMAX if m == 0 else min(RMAX, 3 * 2.302585 * HC / m)
    o.append(f'<path d="{path([(XC, ylog(1)), (XC + end / RMAX * (XD - XC), ylog(exp(-m * end / HC)))])}" '
             f'stroke="{col}" stroke-width="2.2"{d}/>')
o.append("</g>")
for a, b in ((XA, XB), (XC, XD)):
    for r in range(6):
        o.append(f'<text x="{a + r / RMAX * (b - a):.1f}" y="{Y0 + 18}" text-anchor="middle">{r}</text>')
    o.append(f'<text x="{(a + b) / 2}" y="{Y0 + 42}" text-anchor="middle">distance r (fm)</text>')
for v in (0, 0.5, 1, 1.5, 2):
    o.append(f'<text x="{XA - 8}" y="{y(v) + 4:.1f}" text-anchor="end">{v:g}</text>')
for n, s in zip(range(-3, 1), ("0.001", "0.01", "0.1", "1")):
    o.append(f'<text x="{XC - 8}" y="{ylog(10.0 ** n) + 4:.1f}" text-anchor="end">{s}</text>')
o.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">|V| / għc  (1/fm)</text>')
o.append(f'<text transform="translate(362 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">r |V| / għc</text>')
for i, (name, m, col, dash) in enumerate(CURVES):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="M176 {60 + 20 * i}h30" stroke="{col}" stroke-width="2.2"{d}/>'
             f'<text x="214" y="{64 + 20 * i}">{name}</text>')
o.append(f'<text x="590" y="{ylog(1) - 8:.1f}">infinite range</text>')
o.append(f'<text x="592" y="110" fill="{RED}">range 1.43 fm</text>')
o.append(f'<text x="512" y="232" fill="{BLUE}">range 0.25 fm</text>')
o.append(f'<text x="{XA}" y="20" font-weight="bold">Potential</text><text x="{XC}" y="20" font-weight="bold">Potential times distance</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
