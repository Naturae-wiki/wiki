"""Reading a chi-squared value.

Left: chi-squared density for 3 degrees of freedom; the shaded tail beyond the observed 5.7 is the
p-value of the spring-line fit. Right: the range of chi^2/k that a correct model stays in 90% of
the time (5% below, 5% above), against the degrees of freedom k, with the two fits of the page.
Used by content/experimental-methods/statistics-for-physics/chi-squared-test.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp, gamma, lgamma, log, log10
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330


def pdf(x, k):
    return x ** (k / 2 - 1) * exp(-x / 2) / (2 ** (k / 2) * gamma(k / 2)) if x > 0 else 0.0


def cdf(x, k):
    """Series of the regularized lower incomplete gamma function P(k/2, x/2)."""
    a, z = k / 2, x / 2
    if z <= 0:
        return 0.0
    term = total = 1 / a
    n = a
    while term > 1e-13 * total:
        n += 1
        term *= z / n
        total += term
    return total * exp(-z + a * log(z) - lgamma(a))


def quantile(p, k):
    lo, hi = 0.0, 10.0 * k + 30
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cdf(mid, k) < p else (lo, mid)
    return lo


def lx(x):
    return 60 + x / 14 * 245


def ly(d):
    return 270 - d / 0.26 * 230


def rx(k):
    return 390 + log10(k) / 3 * 250


def ry(q):
    return 270 - q / 4 * 230


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: density and p-value ---
OBS = 5.7
xs = [i * 0.1 for i in range(20)] + [2 + i * 0.4 for i in range(31)]
tail = [OBS] + [x for x in xs if x > OBS]
pts = " ".join(f"{lx(x):.1f},{ly(pdf(x, 3)):.1f}" for x in tail)
o.append(f'<polygon points="{lx(OBS):.1f},270 {pts} {lx(14):.1f},270" fill="{RED}" '
         'fill-opacity="0.35"/>')
o.append('<polyline points="' + " ".join(f"{lx(x):.1f},{ly(pdf(x, 3)):.1f}" for x in xs)
         + f'" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
o.append(f'<path d="M{lx(OBS):.1f} 270V{ly(0.15):.1f}" stroke="{RED}" stroke-width="2"/>')
o.append(f'<path d="M60 40V270H305{"".join(f"M{lx(t):.1f} 270v5" for t in range(0, 15, 2))}'
         f'{"".join(f"M60 {ly(t):.1f}h-5" for t in (0, 0.1, 0.2))}" stroke="{INK}" fill="none"/>')
for t in range(0, 15, 2):
    o.append(f'<text x="{lx(t):.1f}" y="290" text-anchor="middle">{t}</text>')
for t in (0, 0.1, 0.2):
    o.append(f'<text x="51" y="{ly(t) + 5:.1f}" text-anchor="end">{t:g}</text>')
o.append(f'<text x="{lx(OBS) + 6:.1f}" y="{ly(0.143):.1f}" fill="{RED}">observed χ² = 5.7</text>')
o.append(f'<text x="{lx(7.4):.1f}" y="{ly(0.062):.1f}" fill="{RED}">'
         f'shaded: p = {1 - cdf(OBS, 3):.2f}</text>')
o.append('<text x="182" y="314" text-anchor="middle">χ², for 3 degrees of freedom</text>')
o.append('<text transform="translate(17 155) rotate(-90)" text-anchor="middle">'
         'probability density</text>')
# --- right: 90% band of chi^2 / k ---
ks = [1, 2, 3, 4, 5, 7, 10, 14, 20, 30, 50, 80, 140, 250, 500, 1000]
up = [(rx(k), ry(quantile(0.95, k) / k)) for k in ks]
dn = [(rx(k), ry(quantile(0.05, k) / k)) for k in ks]
o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in up + dn[::-1])
         + f'" fill="{BLUE}" fill-opacity="0.16"/>')
for side in (up, dn):
    o.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in side)
             + f'" fill="none" stroke="{BLUE}" stroke-width="1.8"/>')
o.append(f'<path d="M390 {ry(1):.1f}H640" stroke="{INK}" stroke-dasharray="6 4"/>')
o.append(f'<path d="M390 40V270H640{"".join(f"M{rx(10**i):.1f} 270v5" for i in range(4))}'
         f'{"".join(f"M390 {ry(t):.1f}h-5" for t in range(5))}" stroke="{INK}" fill="none"/>')
for i in range(4):
    o.append(f'<text x="{rx(10**i):.1f}" y="290" text-anchor="middle">{10**i}</text>')
for t in range(5):
    o.append(f'<text x="381" y="{ry(t) + 5:.1f}" text-anchor="end">{t}</text>')
o.append(f'<circle cx="{rx(3):.1f}" cy="{ry(5.67 / 3):.1f}" r="5" fill="{INK}"/>')
x, y = rx(4), ry(11.97 / 4)
o.append(f'<path d="M{x:.1f} {y - 6:.1f}l6 6l-6 6l-6 -6z" fill="{RED}"/>')
o.append(f'<text x="{x + 12:.1f}" y="{y + 1:.1f}" fill="{RED}">line forced through 0</text>')
o.append(f'<path d="M{rx(3) + 7:.1f} {ry(1.89) - 3:.1f}L{rx(13) - 4:.1f} {ry(2.38) + 2:.1f}" '
         f'stroke="{INK}"/>')
o.append(f'<text x="{rx(13):.1f}" y="{ry(2.38) + 3:.1f}">line with offset</text>')
o.append('<text x="515" y="314" text-anchor="middle">degrees of freedom, k</text>')
o.append('<text transform="translate(357 155) rotate(-90)" text-anchor="middle">χ² / k</text>')
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
