"""Bands of graphene and the pseudospin around a Dirac point.

Nearest-neighbour tight binding with a = 0.246 nm and t = 2.8 eV. Left: the two bands along
Gamma - K - M - Gamma, with the linear approximation at K dashed. Right: contours of equal energy
of the upper band around K, and the relative phase of the two sublattice amplitudes on one of
them, drawn as an arrow.
Used by content/condensed-matter-physics/nanostructures-and-mesoscopics/graphene.md.
Run: python figures/condensed-matter-physics/nanostructures-and-mesoscopics/graphene-dirac-cones.py
"""
from cmath import exp, phase
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 680, 330
A, T = 0.246, 2.8
HV = sqrt(3) / 2 * A * T
BONDS = [(A / 2, A / (2 * sqrt(3))), (-A / 2, A / (2 * sqrt(3))), (0, -A / sqrt(3))]
K = 4 * pi / (3 * A)
MP = (.75 * K, K * sqrt(3) / 4)


def h12(kx, ky):
    return -T * sum(exp(1j * (kx * x + ky * y)) for x, y in BONDS)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
X0, X1, YM, SY = 56, 330, 150, 13
stops = [(0, 0), (K, 0), MP, (0, 0)]
length, marks, path = 0, [0], []
for (ax, ay), (bx, by) in zip(stops, stops[1:]):
    seg = sqrt((bx - ax) ** 2 + (by - ay) ** 2)
    n = max(8, round(seg * 3))
    path += [(length + seg * i / n, ax + (bx - ax) * i / n, ay + (by - ay) * i / n) for i in range(n + 1)]
    length += seg
    marks.append(length)


def px(s):
    return X0 + s / length * (X1 - X0)


out.append(f'<rect x="{X0}" y="25" width="{X1 - X0}" height="250" fill="none" stroke="{INK}"/>')
for s, name in zip(marks, "ΓKMΓ"):
    out.append(f'<path d="M{px(s):.1f} 25V275" stroke="{INK}" stroke-dasharray="1 4"/>'
               f'<text x="{px(s):.1f}" y="292">{name}</text>')
for e in (-9, -6, -3, 0, 3, 6, 9):
    y = YM - SY * e
    out.append(f'<path d="M{X0} {y}h-4" stroke="{INK}"/><text x="{X0 - 7}" y="{y + 4}" text-anchor="end">'
               f'{str(e).replace("-", "−")}</text>')
out.append(f'<path d="M{X0} {YM}H{X1}" stroke="{INK}" stroke-width=".7"/>')
for sign, color in ((1, RED), (-1, BLUE)):
    pts = " ".join(f"{px(s):.1f},{YM - SY * sign * abs(h12(x, y)):.1f}" for s, x, y in path)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"/>')
    d = 6.5
    out.append(f'<path d="M{px(K - d):.1f} {YM - SY * sign * HV * d:.1f}L{px(K):.1f} {YM}'
               f'L{px(K + d):.1f} {YM - SY * sign * HV * d:.1f}" fill="none" stroke="{INK}" stroke-dasharray="5 3"/>')
out.append(f'<rect x="{px(K) + 4:.1f}" y="36" width="92" height="16" fill="#fff"/>'
           f'<text x="{px(K) + 6:.1f}" y="48" fill="{RED}" text-anchor="start">π* band, empty</text>'
           f'<rect x="{px(K) + 4:.1f}" y="250" width="76" height="16" fill="#fff"/>'
           f'<text x="{px(K) + 6:.1f}" y="262" fill="{BLUE}" text-anchor="start">π band, full</text>')
out.append(f'<text transform="translate(16 {YM}) rotate(-90)">energy (eV)</text>')
out.append(f'<text x="{(X0 + X1) / 2:.1f}" y="314">wave vector</text>')

CX, CY, S = 520, 150, 23.0            # pixels per 1/nm


def radius(e, th):
    lo, hi = 0.0, 7.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if abs(h12(K + mid * cos(th), mid * sin(th))) < e:
            lo = mid
        else:
            hi = mid
    return lo


for e, dash in ((0.5, ""), (1.25, ""), (2.0, "")):
    pts = " ".join(f"{CX + S * radius(e, i * pi / 36) * cos(i * pi / 36):.1f},"
                   f"{CY - S * radius(e, i * pi / 36) * sin(i * pi / 36):.1f}" for i in range(72))
    out.append(f'<polygon points="{pts}" fill="none" stroke="{RED if e == 1.25 else INK}" '
               f'stroke-width="{2 if e == 1.25 else 1}"/>')
for i in range(12):
    th = i * pi / 6
    r = radius(1.25, th)
    x, y = CX + S * r * cos(th), CY - S * r * sin(th)
    # upper state (1, exp(-i arg h12))/sqrt2: relative phase of B with respect to A
    p = -phase(h12(K + r * cos(th), r * sin(th)))
    ux, uy = cos(p), -sin(p)
    tx, ty = x + 13 * ux, y + 13 * uy
    out.append(f'<path d="M{x - 11 * ux:.1f} {y - 11 * uy:.1f}L{tx:.1f} {ty:.1f}" stroke="{BLUE}" stroke-width="2"/>'
               f'<polygon fill="{BLUE}" points="{tx + 3 * ux:.1f},{ty + 3 * uy:.1f} {tx - 5 * ux - 4 * uy:.1f},{ty - 5 * uy + 4 * ux:.1f} '
               f'{tx - 5 * ux + 4 * uy:.1f},{ty - 5 * uy - 4 * ux:.1f}"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="3" fill="{INK}"/><text x="{CX + 5}" y="{CY - 6}" text-anchor="start">K</text>')
out.append(f'<text x="{CX}" y="20">contours at 0.5, 1.25 and 2 eV</text>')
out.append(f'<path d="M596 275h{S * 2:.0f}M596 271v8M{596 + S * 2:.0f} 271v8" stroke="{INK}"/>'
           f'<text x="{596 + S:.0f}" y="292">2 / nm</text>')
out.append(f'<text x="{CX}" y="314">upper band around K; arrows: pseudospin</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
