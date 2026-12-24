"""Local conservation of a Noether charge, in natural units.

A massless complex field phi = A exp(-(x-t)^2/2) exp(ik(x-t)) with total charge 1 has the charge
density j0 = exp(-(x-t)^2)/sqrt(pi) and an equal current j1. (a) The density at three times, and a
fixed region V from x = 2 to x = 5. (b) The charge inside V, and the charge that has come in
through x = 2 minus what has gone out through x = 5, obtained by integrating the currents in time.
Used by content/mechanics/classical-field-theory/noethers-theorem-for-fields.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/classical-field-theory/charge-through-a-region.py
"""
from math import erf, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
LEFT, RIGHT = 2.0, 5.0
Y0, Y1 = 235, 45


def j(x, t):
    """Charge density and current (equal for a massless wave moving right)."""
    return exp(-(x - t) ** 2) / sqrt(pi)


def charge(t):
    return 0.5 * (erf(RIGHT - t) - erf(LEFT - t))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def ax(x):
    return 48 + (x + 2.2) / 11.2 * 280


def ay(v):
    return Y0 - v / 0.72 * (Y0 - Y1)


def bx(t):
    return 392 + t / 8 * 255


def by(q):
    return Y0 - (q + 1.1) / 2.4 * (Y0 - Y1)


def poly(pts, color, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="2" {extra}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<rect x="{ax(2):.1f}" y="{Y1}" width="{ax(5) - ax(2):.1f}" height="{Y0 - Y1}" fill="{OCHRE}" fill-opacity="0.16"/>',
       f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M{ax(-2.2):.1f} {Y1}V{Y0}H{ax(9):.1f}'
           + "".join(f"M{ax(x):.1f} {Y0}v4" for x in range(-2, 9, 2))
           + "".join(f"M{ax(-2.2):.1f} {ay(v):.1f}h-4" for v in (0, 0.2, 0.4, 0.6)) + '"/>')
out.append(f'<path d="M{ax(2):.1f} {Y1}V{Y0}M{ax(5):.1f} {Y1}V{Y0}" stroke="{OCHRE}" stroke-dasharray="4 3"/>')
TIMES = [(0, BLUE, ""), (3.5, RED, 'stroke-dasharray="7 4"'), (6.5, GREEN, 'stroke-dasharray="2 4"')]
for t, col, d in TIMES:
    out.append(poly([(ax(t - 2.2 + 0.11 * i), ay(j(t - 2.2 + 0.11 * i, t))) for i in range(41)], col, d))
# (b)
out.append(f'<path d="M{bx(0)} {Y1}V{Y0}H{bx(8)}M{bx(0)} {by(0):.1f}H{bx(8)}'
           + "".join(f"M{bx(t):.1f} {Y0}v4" for t in range(0, 9, 2))
           + "".join(f"M{bx(0)} {by(q):.1f}h-4" for q in (-1, 0, 1)) + '"/>')
n = 80
q0, cin, cout = charge(0), 0.0, 0.0
IN, OUT, SUM = [(0, 0.0)], [(0, 0.0)], [(0, q0)]
sub, dt = 50, 8 / n / 50
for i in range(n):
    for m in range(sub):
        tm = i * 8 / n + (m + 0.5) * dt
        cin += j(LEFT, tm) * dt
        cout += j(RIGHT, tm) * dt
    IN.append(((i + 1) * 8 / n, cin))
    OUT.append(((i + 1) * 8 / n, -cout))
    SUM.append(((i + 1) * 8 / n, q0 + cin - cout))
assert max(abs(q - charge(t)) for t, q in SUM) < 1e-4
out.append(poly([(bx(t), by(q)) for t, q in IN[::2]], BLUE, 'stroke-dasharray="7 4"'))
out.append(poly([(bx(t), by(q)) for t, q in OUT[::2]], GREEN, 'stroke-dasharray="2 4"'))
out.append(poly([(bx(t), by(q)) for t, q in SUM[::2]], RED))
out.append("</g>")
out.append(f'<text x="8" y="18">(a) charge density {it("j")}⁰ at three times</text>'
           f'<text x="368" y="18">(b) balance of charge in the region</text>')
for t, col, _ in TIMES:
    out.append(f'<text x="{ax(t) - (18 if t == 0 else 24):.1f}" y="{ay(0.585):.1f}" fill="{col}">{it("t")} = {t:g}</text>')
out.append(f'<text x="{ax(3.5) - 22:.1f}" y="{Y1 + 14}">region</text>')
for x in range(-2, 9, 2):
    out.append(f'<text x="{ax(x) - (9 if x < 0 else 4):.1f}" y="{Y0 + 18}">{str(x).replace("-", "−")}</text>')
for v in (0, 0.2, 0.4, 0.6):
    out.append(f'<text x="{ax(-2.2) - 8:.1f}" y="{ay(v) + 4:.1f}" text-anchor="end">{v:g}</text>')
out.append(f'<text x="170" y="{Y0 + 37}">position {it("x")}</text>')
for t in range(0, 9, 2):
    out.append(f'<text x="{bx(t) - 4:.1f}" y="{Y0 + 18}">{t}</text>')
for q in (-1, 0, 1):
    out.append(f'<text x="{bx(0) - 8}" y="{by(q) + 4:.1f}" text-anchor="end">{str(q).replace("-", "−")}</text>')
out.append(f'<text x="495" y="{Y0 + 37}">time {it("t")}</text>')
out.append(f'<text x="{bx(4.75):.1f}" y="{by(1) - 7:.1f}" fill="{BLUE}">in through {it("x")} = 2</text>')
out.append(f'<text x="{bx(1.6):.1f}" y="{by(-0.8):.1f}" fill="{GREEN}">out through {it("x")} = 5</text>')
out.append(f'<text x="{bx(5.7):.1f}" y="{by(0.42):.1f}" fill="{RED}">inside</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
