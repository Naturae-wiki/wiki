"""Complete elliptic integrals and the Jacobi function sn.

(a) K(k) and E(k), equal to pi/2 at k = 0; K grows without limit as k -> 1 while E falls to 1.
(b) sn(u, k) over a positive half-wave and beyond for k = 0 (the sine), 0.9 and 0.999: the period
4K grows and the top flattens; the limit k = 1 is tanh u.
Everything is computed here with the arithmetic-geometric mean.
Used by content/differential-equations/special-functions/elliptic-integrals-and-functions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/elliptic-integrals-and-sn.py
"""
from math import asin, pi, sin, sqrt, tanh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 300
Y0, Y1 = 245, 42


def agm(k):
    """Lists a_n and c_n of the arithmetic-geometric mean started from 1 and k'."""
    a, b, c = [1.0], sqrt(1 - k * k), [k]
    while c[-1] > 1e-15:
        an = a[-1]
        a.append((an + b) / 2)
        c.append((an - b) / 2)
        b = sqrt(an * b)
        if len(a) > 40:
            break
    return a, c


def big_k(k):
    return pi / (2 * agm(k)[0][-1])


def big_e(k):
    _, c = agm(k)
    return big_k(k) * (1 - sum(2 ** (n - 1) * x * x for n, x in enumerate(c)))


def sn(u, k):
    """Descending Landen (AGM) algorithm."""
    if k == 0:
        return sin(u)
    a, c = agm(k)
    n = len(a) - 1
    phi = 2 ** n * a[n] * u
    for i in range(n, 0, -1):
        phi = (phi + asin(c[i] / a[i] * sin(phi))) / 2
    return sin(phi)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(pts, color, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="2" {extra}/>'


def ax(k):
    return 40 + k * 230


def ay(v):
    return Y0 - v / 4.6 * (Y0 - Y1)


def bx(u):
    return 335 + u / 10 * 312


def by(s):
    return (Y0 + Y1) / 2 - s * 88


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M{ax(0)} {Y1}V{Y0}H{ax(1.02):.1f}' + "".join(f"M{ax(k):.1f} {Y0}v4" for k in (0, 0.25, 0.5, 0.75, 1))
           + "".join(f"M{ax(0)} {ay(v):.1f}h-4" for v in range(5)) + '"/>')
out.append(f'<path d="M{ax(1)} {Y1}V{Y0}M{ax(0)} {ay(pi / 2):.1f}H{ax(1)}" stroke-dasharray="2 4"/>')
ks = [i / 25 for i in range(24)] + [0.95, 0.97, 0.98, 0.99, 0.995, 0.998, 0.999]
out.append(poly([(ax(k), ay(big_k(k))) for k in ks], RED))
out.append(poly([(ax(k), ay(big_e(k))) for k in ks] + [(ax(1), ay(1))], BLUE, 'stroke-dasharray="7 4"'))
out.append(f'<path d="M{bx(0)} {by(1.1):.1f}V{by(-1.1):.1f}M{bx(0)} {by(0):.1f}H{bx(10)}'
           + "".join(f"M{bx(0)} {by(s):.1f}h-4" for s in (-1, 0, 1))
           + "".join(f"M{bx(u):.1f} {by(0) - 3:.1f}v6" for u in (2, 4, 6, 8, 10)) + '"/>')
for k, col, d in ((0, BLUE, 'stroke-dasharray="2 4"'), (0.9, GREEN, 'stroke-dasharray="7 4"'), (0.999, RED, "")):
    out.append(poly([(bx(i / 8), by(sn(i / 8, k))) for i in range(81)], col, d))
out.append("</g>")
for k, v, f in ((sqrt(0.5), big_k(sqrt(0.5)), RED), (sqrt(0.5), big_e(sqrt(0.5)), BLUE)):
    out.append(f'<circle cx="{ax(k):.1f}" cy="{ay(v):.1f}" r="4.5" fill="{f}"/>')
out.append(f'<text x="8" y="18">(a) complete elliptic integrals</text><text x="306" y="18">(b) the function sn({it("u")}, {it("k")})</text>')
for k in (0, 0.25, 0.5, 0.75, 1):
    out.append(f'<text x="{ax(k) - (4 if k in (0, 1) else 12):.1f}" y="{Y0 + 18}">{k:g}</text>')
for v in range(5):
    out.append(f'<text x="{ax(0) - 8}" y="{ay(v) + 4:.1f}" text-anchor="end">{v}</text>')
out.append(f'<text x="118" y="{Y0 + 37}">modulus {it("k")}</text>')
out.append(f'<text x="{ax(0.86):.1f}" y="{ay(3.2):.1f}" fill="{RED}" text-anchor="end">{it("K")}, first kind</text>')
out.append(f'<text x="{ax(0.42):.1f}" y="{ay(0.95):.1f}" fill="{BLUE}">{it("E")}, second kind</text>')
out.append(f'<text x="{ax(0.05):.1f}" y="{ay(pi / 2) - 8:.1f}">π/2</text>')
for s in (-1, 0, 1):
    out.append(f'<text x="{bx(0) - 8}" y="{by(s) + 4:.1f}" text-anchor="end">{str(s).replace("-", "−")}</text>')
for u in (2, 4, 6, 8, 10):
    out.append(f'<text x="{bx(u) - (4 if u < 10 else 10):.1f}" y="{by(0) + 17:.1f}" stroke="#fff" stroke-width="3" paint-order="stroke">{u}</text>')
out.append(f'<text x="{bx(5):.1f}" y="{Y0 + 37}">{it("u")}</text>')
out.append(f'<text x="{bx(4.3):.1f}" y="{by(-1) + 18:.1f}" fill="{BLUE}">{it("k")} = 0</text>')
out.append(f'<text x="{bx(6.2):.1f}" y="{by(-1) + 18:.1f}" fill="{GREEN}">{it("k")} = 0.9</text>')
out.append(f'<text x="{bx(3.5):.1f}" y="{by(1) - 8:.1f}" fill="{RED}">{it("k")} = 0.999</text>')
out.append("</svg>")
assert abs(big_k(sqrt(0.5)) - 1.8540746773) < 1e-9 and abs(sn(1.5, 0.9999999) - tanh(1.5)) < 1e-5
assert abs(sn(big_k(0.9), 0.9) - 1) < 1e-12
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print([round(big_k(k), 4) for k in (0.9, 0.999)], big_e(sqrt(5) / 3))
