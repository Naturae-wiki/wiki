"""Ladder operators acting on the levels of the quantum harmonic oscillator.

Left: the parabolic potential with the wave functions of the first four levels, each drawn on its
own energy. Right: the same levels as rungs, with the factor that a-dagger (up) or a (down)
produces between neighbours. The two panels share the energy axis.
Wave functions come from the recurrence that a-dagger itself gives:
psi_(n+1) = [sqrt(2) xi psi_n - sqrt(n) psi_(n-1)] / sqrt(n+1), with xi = x sqrt(m omega/hbar).
Used by content/quantum-mechanics/one-dimensional-problems/ladder-operators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/one-dimensional-problems/oscillator-ladder.py
"""
from math import exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 350
Y0, Y1 = 298, 24
E_MAX, XI = 4.3, 4.2


def px(x):
    """Dimensionless position -> pixel column of the left panel."""
    return 62 + (x + XI) / (2 * XI) * 270


def py(e):
    """Energy in units of hbar omega -> pixel row."""
    return Y0 - e / E_MAX * (Y0 - Y1)


def psi(n, x):
    """Oscillator eigenfunction n, built up from the Gaussian by the ladder recurrence."""
    below, here = 0.0, pi ** -0.25 * exp(-x * x / 2)
    for k in range(n):
        below, here = here, (sqrt(2) * x * here - sqrt(k) * below) / sqrt(k + 1)
    return here


def arrow(x, ya, yb, color, dash=""):
    """Vertical arrow from row ya to row yb."""
    s = 7 if yb < ya else -7
    return (f'<path d="M{x} {ya:.1f}V{yb:.1f}" stroke="{color}" stroke-width="1.8"{dash}/>'
            f'<path d="M{x - 4} {yb + s:.1f}L{x} {yb:.1f}L{x + 4} {yb + s:.1f}" '
            f'stroke="{color}" stroke-width="1.8"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M{px(-XI):.1f} {Y1}V{Y0}H{px(XI):.1f}"/>')
out.append('<path d="' + "".join(f"M{px(x):.1f} {Y0}v4" for x in range(-4, 5, 2)) + '"/>')
xm = sqrt(2 * E_MAX)
par = " ".join(f"{px(x):.1f},{py(x * x / 2):.1f}" for x in (xm * i / 20 for i in range(-20, 21)))
out.append(f'<polyline points="{par}" stroke-dasharray="6 3"/>')
for n in range(4):
    e = n + 0.5
    out.append(f'<path d="M{px(-XI):.1f} {py(e):.1f}h-4M{px(-XI):.1f} {py(e):.1f}H{px(XI):.1f}" '
               f'stroke-width="0.7"/>')
    pts = " ".join(f"{px(x):.1f},{py(e + 0.5 * psi(n, x)):.1f}"
                   for x in (i * 0.1 for i in range(-41, 42)))
    out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2"/>')
    out.append(f'<path d="M430 {py(e):.1f}H570" stroke-width="2.4"/>')
for n in range(3):
    lo, hi = py(n + 0.5) - 4, py(n + 1.5) + 4
    out.append(arrow(465, lo, hi, RED))
    out.append(arrow(535, hi, lo, BLUE, ' stroke-dasharray="6 3"'))
out.append(arrow(535, py(0.5) + 4, py(0.5) + 23, BLUE, ' stroke-dasharray="6 3"'))
out.append("</g>")

out.append('<g text-anchor="middle">')
for x in range(-4, 5, 2):
    out.append(f'<text x="{px(x):.1f}" y="{Y0 + 17}">{str(x).replace("-", "−")}</text>')
out.append(f'<text x="{px(0):.1f}" y="{Y0 + 38}">position x in units of √(ħ/mω)</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)">'
           f'energy E / ħω</text>')
out.append(f'<text x="535" y="{py(0.5) + 39:.1f}" fill="{BLUE}">0: no state below</text>')
out.append(f'<text x="450" y="18" fill="{RED}">a† raises (solid)</text>')
out.append(f'<text x="582" y="18" fill="{BLUE}">a lowers (dashed)</text>')
out.append("</g>")
for n in range(4):
    y = py(n + 0.5)
    out.append(f'<text x="{px(-XI) - 7:.1f}" y="{y + 4:.1f}" text-anchor="end">{n + 0.5}</text>')
    out.append(f'<text x="578" y="{y + 4:.1f}">|{n}&gt;</text>')
for n in range(3):
    y = py(n + 1) + 4
    f = "1" if n == 0 else f"√{n + 1}"
    out.append(f'<text x="457" y="{y:.1f}" text-anchor="end" fill="{RED}">× {f}</text>')
    out.append(f'<text x="544" y="{y:.1f}" fill="{BLUE}">× {f}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
