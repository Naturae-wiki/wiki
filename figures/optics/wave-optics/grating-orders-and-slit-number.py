"""Intensity pattern of gratings with 2, 5 and 12 slits, spacing d = 4 a (a = slit width).

Each panel shows I / (N^2 I1) = envelope * (sin(N delta / 2) / (N sin(delta / 2)))^2 against
d sin(theta) / lambda, with the single-slit envelope dashed.
Used by content/optics/wave-optics/diffraction-gratings.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/grating-orders-and-slit-number.py
"""
from math import pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 400
RATIO = 4                               # d / a
X0, X1, QA, QB = 70, 645, -1.0, 5.0
PANELS = ((2, 120), (5, 230), (12, 340))  # number of slits, pixel row of the zero line
HP = 88                                 # height of a panel in pixels


def envelope(q):
    """Single-slit factor at q = d sin(theta) / lambda."""
    b = pi * q / RATIO
    return 1.0 if abs(b) < 1e-9 else (sin(b) / b) ** 2


def comb(q, n):
    s = sin(pi * q)
    return 1.0 if abs(s) < 1e-9 else (sin(n * pi * q) / (n * s)) ** 2


def px(q):
    return X0 + (q - QA) / (QB - QA) * (X1 - X0)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
for n, y0 in PANELS:
    out.append(f'<path d="M{X0} {y0 - HP}V{y0}H{X1}M{X0} {y0 - HP}h-4M{X0} {y0}h-4'
               + "".join(f"M{px(m):.1f} {y0}v4" for m in range(-1, 6)) + '"/>')
    env = " ".join(f"{px(i / 10):.0f},{y0 - HP * envelope(i / 10):.1f}" for i in range(-10, 51))
    out.append(f'<polyline points="{env}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="6 3"/>')
    step = {2: 20, 5: 50, 12: 96}[n]   # samples per order, a multiple of N so that zeros are hit
    pts = " ".join(f"{px(i / step):.1f},{y0 - HP * envelope(i / step) * comb(i / step, n):.1f}"
                   for i in range(-step, 5 * step + 1))
    out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="1.7"/>')
out.append('</g>')
for n, y0 in PANELS:
    out.append(f'<text x="{X1}" y="{y0 - HP + 14}" text-anchor="end" font-weight="bold">N = {n}</text>')
    out.append(f'<text x="{X0 - 8}" y="{y0 - HP + 5}" text-anchor="end">1</text>'
               f'<text x="{X0 - 8}" y="{y0 + 5}" text-anchor="end">0</text>')
y0 = PANELS[0][1]
out.append(f'<text x="{px(4):.1f}" y="{y0 - 24}" text-anchor="middle">order 4 missing</text>')
out.append(f'<path d="M{px(4):.1f} {y0 - 19}v11m-3 -5l3 5l3 -5" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0 + 180} 14h28" stroke="{RED}" stroke-width="1.5" stroke-dasharray="6 3"/>'
           f'<text x="{X0 + 215}" y="18">single-slit envelope</text>')
yb = PANELS[-1][1]
for m in range(-1, 6):
    out.append(f'<text x="{px(m):.1f}" y="{yb + 19}" text-anchor="middle">'
               f'{str(m).replace("-", "−")}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{yb + 44}" text-anchor="middle">d sin θ / λ</text>')
out.append(f'<text transform="translate(30 {(PANELS[0][1] - HP + yb) / 2}) rotate(-90)" '
           f'text-anchor="middle">intensity / N²I₁</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
