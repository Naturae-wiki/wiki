"""Removing a partition between two gases, and the entropy change that counting predicts.

Left: different gases mix, a gas in contact with itself does not change. Right: predicted entropy
change per particle for two equal samples of the same gas, with N atoms each: ln 2 if the
atoms are counted as distinguishable, ln(4^N (N!)^2 / (2N)!) / 2N with the factor 1/N!.
Used by content/statistical-mechanics/foundations/gibbs-paradox.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/foundations/gibbs-paradox-counting.py
"""
from math import lgamma, log, log10
from pathlib import Path
from random import Random

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 310
X0, X1, Y0, Y1 = 400, 660, 250, 36
S_MAX = 0.8
rng = Random(4)


def lx(n):
    return X0 + log10(n) / 4 * (X1 - X0)


def sy(s):
    return Y0 - s / S_MAX * (Y0 - Y1)


def per_particle(n):
    """Entropy change / (2N k) when the atoms are indistinguishable."""
    return (2 * n * log(2) + 2 * lgamma(n + 1) - lgamma(2 * n + 1)) / (2 * n)


def atom(kind, x, y):
    if kind == "a":
        return f'<circle cx="{x}" cy="{y}" r="4" fill="{RED}"/>'
    return f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="none" stroke="{BLUE}" stroke-width="2"/>'


def box(x, y, kinds, wall):
    """Box of 6 x 3 sites; kinds[i] is the gas of site i, row by row."""
    s = f'<rect x="{x}" y="{y}" width="132" height="66" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    if wall:
        s += f'<path d="M{x + 66} {y}v66" stroke="{INK}" stroke-width="3"/>'
    for i, kind in enumerate(kinds):
        cx = x + 11 + 22 * (i % 6) + rng.randint(-4, 4)
        s += atom(kind, cx, y + 12 + 21 * (i // 6) + rng.randint(-4, 4))
    return s


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
mixed = list("aaaaaaaaabbbbbbbbb")
rng.shuffle(mixed)
for y, before, after in ((44, "aaabbb" * 3, mixed), (180, "a" * 18, "a" * 18)):
    out.append(box(12, y, before, True))
    out.append(f'<path d="M154 {y + 33}h26m-7 -5l7 5l-7 5" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    out.append(box(190, y, after, False))
out.append('<g text-anchor="middle">')
out.append('<text x="167" y="28">two different gases</text>')
out.append(f'<text x="167" y="134">observed: ΔS = 2Nk ln 2</text>')
out.append('<text x="167" y="168">the same gas on both sides</text>')
out.append(f'<text x="167" y="270">observed: ΔS = 0</text>')
for e, label in enumerate(("1", "10", "100", "1000", "10000")):
    out.append(f'<text x="{lx(10 ** e):.1f}" y="{Y0 + 17}">{label}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}">atoms on each side, N</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="20">same gas: predicted by counting</text>')
out.append(f'<text transform="translate(356 {(Y0 + Y1) / 2}) rotate(-90)">'
           f'ΔS / (2Nk)</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for s in (0, 0.2, 0.4, 0.6, 0.8):
    out.append(f'<text x="{X0 - 8}" y="{sy(s) + 4:.1f}">{s:g}</text>')
out.append("</g>")
out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1}V{Y0}H{X1}'
           + "".join(f"M{lx(10 ** e):.1f} {Y0}v4" for e in range(5))
           + "".join(f"M{X0} {sy(s):.1f}h-4" for s in (0, 0.2, 0.4, 0.6, 0.8)) + '"/>')
out.append(f'<path d="M{X0} {sy(log(2)):.1f}H{X1}" stroke="{RED}" stroke-width="2" stroke-dasharray="8 4"/>')
ns = sorted({round(10 ** (i / 12)) for i in range(49)})
pts = " ".join(f"{lx(n):.1f},{sy(per_particle(n)):.1f}" for n in ns)
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2"/></g>')
for n in (1, 10, 100, 1000, 10000):
    out.append(f'<circle cx="{lx(n):.1f}" cy="{sy(per_particle(n)):.1f}" r="4" fill="{BLUE}"/>')
out.append(f'<text x="{X0 + 34}" y="{sy(log(2)) + 18:.1f}" fill="{RED}">without 1/N! : ln 2, for any N</text>')
out.append(f'<text x="{lx(14):.1f}" y="{sy(0.14):.1f}" fill="{BLUE}">with 1/N! : tends to 0</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
