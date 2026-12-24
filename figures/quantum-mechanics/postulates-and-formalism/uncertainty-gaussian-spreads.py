"""Two minimum-uncertainty Gaussian states, seen in position and in momentum.

Left: |psi(x)|^2 for spreads dx = 0.5 and 1.5 in units of a length a. Right: the momentum densities
|phi(p)|^2 of the same states, with dp = hbar/(2 dx), in units of hbar/a. Bars mark one standard
deviation on each side of the mean.
Used by content/quantum-mechanics/postulates-and-formalism/uncertainty-principle.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/postulates-and-formalism/uncertainty-gaussian-spreads.py
"""
from math import exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 700, 330
Y0, SY = 265, 185                 # baseline row, pixels per unit density
U = 34                            # pixels per unit on both horizontal axes
STATES = [(0.5, RED, "", 2.4), (1.5, BLUE, "7 4", 2.0)]   # dx, colour, dashes, line width


def density(u, s):
    return exp(-u * u / (2 * s * s)) / (s * sqrt(2 * pi))


def text(x, y, s, colour=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif">']
for xc, kind in ((180, "x"), (520, "p")):
    out.append(f'<path d="M{xc - 4.4 * U:.1f} {Y0}H{xc + 4.4 * U:.1f}' +
               "".join(f"M{xc + U * i} {Y0}v5" for i in range(-4, 5)) + f'" stroke="{INK}" fill="none"/>')
    out += [text(xc + U * i, Y0 + 19, str(i).replace("-", "−"), size=11) for i in range(-4, 5, 2)]
    out.append(text(xc, Y0 + 42, 'position x / a' if kind == "x"
                    else 'momentum p / (ħ/a)'))
    out.append(text(xc, 20, '|ψ(x)|²' if kind == "x" else '|φ(p)|²', size=15))
    for dx, colour, dash, width in STATES:
        s = dx if kind == "x" else 1 / (2 * dx)
        pts = " ".join(f"{xc + U * u:.1f},{Y0 - SY * density(u, s):.1f}" for u in (i / 20 - 4.4 for i in range(177)))
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{width}"{d}/>')
        y = Y0 - SY * density(s, s)                         # height of the curve at one spread
        out.append(f'<path d="M{xc - U * s:.1f} {y:.1f}H{xc + U * s:.1f}M{xc - U * s:.1f} {y - 5:.1f}v10'
                   f'M{xc + U * s:.1f} {y - 5:.1f}v10" stroke="{colour}" stroke-width="1.5"/>')
        name = f'Δx = {dx:g} a' if kind == "x" else f'Δp = {s:.2g} ħ/a'
        out.append(text(xc + U * s + 9, y - 2, name, colour, "start", 12))
out.append(text(350, 150, "Fourier", size=12) + text(350, 166, "transform", size=12))
out.append(f'<path d="M322 178H376M370 174l6 4l-6 4" stroke="{INK}" fill="none"/>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
