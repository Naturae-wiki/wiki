"""Perturbative QCD for e+ e- -> hadrons.

Left: diagrams for a virtual photon turning into a quark pair: lowest order, emission of a real
gluon, exchange of a virtual gluon. Right: the ratio R at a centre-of-mass energy of 34 GeV, with
photon exchange and five massless flavours, against the arbitrary renormalization scale mu, at
order alpha_s, alpha_s^2 and alpha_s^3 (coefficients 1, 1.409, -12.80, two-loop running from
0.1176 at the Z mass). The true value cannot depend on mu, and the curves flatten order by order.
Used by content/quantum-field-theory/quantum-chromodynamics/perturbative-qcd.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/quantum-chromodynamics/electron-positron-to-hadrons.py
"""
from math import cos, exp, hypot, log, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 340
YT, YB = 34, 284
A_Z, M_Z, Q = 0.1176, 91.1876, 34.0
C2, C3 = 1.4092, -12.805                 # for five flavours
B0, B1 = 23 / 12, 29 / 12                # beta coefficients for the expansion in alpha_s / pi
R_MIN, R_MAX = 3.78, 3.90


def coupling(mu):
    """alpha_s / pi at the scale mu, two loops, five flavours."""
    a, n = A_Z / pi, 400
    h = 2 * log(mu / M_Z) / n
    f = lambda v: -B0 * v * v - B1 * v ** 3
    for _ in range(n):
        k1 = f(a)
        k2 = f(a + h * k1 / 2)
        a += h * k2
    return a


def ratio(r, order):
    """R at the scale mu = r Q."""
    a, L = coupling(r * Q), 2 * log(r)
    s = 1 + a
    if order > 1:
        s += a ** 2 * (C2 + B0 * L)
    if order > 2:
        s += a ** 3 * (C3 + (2 * B0 * C2 + B1) * L + B0 ** 2 * L ** 2)
    return 11 / 3 * s


def px(r):
    return 392 + (log(r) / log(2) + 2) / 4 * 270


def py(v):
    return YB - (v - R_MIN) / (R_MAX - R_MIN) * (YB - YT)


def wave(x0, y0, x1, y1, n, amp=4):
    """Photon."""
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    pts = []
    for i in range(n * 8 + 1):
        s, o = d * i / (n * 8), amp * sin(2 * pi * i / 8)
        pts.append(f"{x0 + s * ux - o * uy:.1f},{y0 + s * uy + o * ux:.1f}")
    return f'<polyline points="{" ".join(pts)}"/>'


def curl(x0, y0, x1, y1, n, rad=4.5):
    """Gluon."""
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    pts, m = [], n * 10
    for i in range(m + 1):
        t = 2 * pi * i / 10
        s = rad + (d - 2 * rad) * i / m - rad * cos(t)
        o = rad * sin(t)
        pts.append(f"{x0 + s * ux - o * uy:.1f},{y0 + s * uy + o * ux:.1f}")
    return f'<polyline points="{" ".join(pts)}" stroke="{RED}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}" stroke-width="1.6">']
for y in (62, 166, 270):
    out.append(wave(30, y, 100, y, 5))
    out.append(f'<path d="M100 {y}L200 {y - 36}M100 {y}L200 {y + 36}"/>')
out.append(curl(140, 151.6, 204, 172, 7))
out.append(curl(155, 250.2, 155, 289.8, 5))
out.append("</g>")
for y in (62, 166, 270):
    out.append(f'<circle cx="100" cy="{y}" r="2.6"/>')
    for s in (-1, 1):                       # arrows of the fermion line
        x, v = (122, y - 7.9) if s < 0 else (122, y + 7.9)
        a = -19.8 if s < 0 else 199.8
        out.append(f'<path transform="translate({x} {v:.1f}) rotate({a})" d="M6 0l-9 -4v8z"/>')
for c in ((140, 151.6), (155, 250.2), (155, 289.8)):
    out.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="2.6"/>')
out.append(f'<g fill="none" stroke="{INK}"><path d="M{px(.25):.1f} {YT}V{YB}H{px(4):.1f}'
           + "".join(f"M{px(r):.1f} {YB}v4" for r in (.25, .5, 1, 2, 4))
           + "".join(f"M{px(.25):.1f} {py(v):.1f}h-4" for v in (3.78, 3.81, 3.84, 3.87, 3.90)) + '"/>')
out.append(f'<path d="M{px(1):.1f} {YT + 62}V{YB}" stroke-dasharray="2 4"/>')
for o, c, d in ((1, INK, "6 4"), (2, GREEN, "2 4"), (3, BLUE, "")):
    rs = [2 ** (i / 15 - 2) for i in range(61)]
    p = " ".join(f"{px(r):.1f},{py(ratio(r, o)):.1f}" for r in rs if R_MIN <= ratio(r, o) <= R_MAX)
    out.append(f'<polyline points="{p}" stroke="{c}" stroke-width="2.2"'
               + (f' stroke-dasharray="{d}"' if d else "") + "/>")
for i, (c, d) in enumerate(((INK, "6 4"), (GREEN, "2 4"), (BLUE, ""))):
    out.append(f'<path d="M520 {46 + 20 * i}h28" stroke="{c}" stroke-width="2.2"'
               + (f' stroke-dasharray="{d}"' if d else "") + "/>")
out.append("</g>")
for i, s in enumerate(("order αₛ", "order αₛ²", "order αₛ³")):
    out.append(f'<text x="556" y="{50 + 20 * i}">{s}</text>')
for y, a, b in ((62, "lowest order", "2 jets"), (166, "real gluon", "2 or 3 jets"), (270, "virtual gluon", "2 jets")):
    out.append(f'<text x="222" y="{y - 2}">{a}</text><text x="222" y="{y + 15}">{b}</text>')
    out.append(f'<text x="46" y="{y - 12}">γ*</text>')
    out.append(f'<text x="204" y="{y - 34}">q</text><text x="204" y="{y + 42}">q̄</text>')
out.append(f'<text x="186" y="186" fill="{RED}">g</text>')
out.append('<g text-anchor="middle">')
for r, s in ((.25, "¼"), (.5, "½"), (1, "1"), (2, "2"), (4, "4")):
    out.append(f'<text x="{px(r):.1f}" y="{YB + 18}">{s}</text>')
out.append(f'<text x="{px(1):.1f}" y="{YB + 40}">renormalization scale μ / Q, with Q = 34 GeV</text>')
out.append(f'<text transform="translate(336 {(YT + YB) / 2}) rotate(-90)">predicted ratio R</text></g>')
out.append('<g text-anchor="end">')
for v in (3.78, 3.81, 3.84, 3.87, 3.90):
    out.append(f'<text x="{px(.25) - 8:.1f}" y="{py(v) + 4:.1f}">{v:.2f}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
