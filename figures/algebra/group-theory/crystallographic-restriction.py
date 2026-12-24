"""The crystallographic restriction: which rotation orders a lattice allows.

A rotation by 2 pi / n that maps a lattice to itself is an integer matrix in a lattice basis, so
its trace 1 + 2 cos(2 pi / n) is an integer, and therefore so is 2 cos(2 pi / n). The figure
plots 2 cos(2 pi / n) for n = 1 ... 8 against the integer levels -2 ... 2: only n = 1, 2, 3, 4, 6
land on an integer (filled markers); n = 5, 7, 8 do not (open markers).
Used by content/algebra/group-theory/point-groups-and-space-groups.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/group-theory/crystallographic-restriction.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 560, 300
X0, DX = 90, 56             # pixel column of n = 1 and spacing between orders
Y_MID, DY = 140, 45         # pixel row of the value 0 and pixels per unit
N_MAX = 8


def value(n):
    """2 cos(2 pi / n): the trace of the rotation minus 1."""
    return 2 * cos(2 * pi / n)


def allowed(n):
    return abs(value(n) - round(value(n))) < 1e-9


def px(n):
    return X0 + (n - 1) * DX


def py(v):
    return round(Y_MID - v * DY)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<g fill="none" stroke="{INK}" stroke-dasharray="3 4" stroke-opacity="0.6">')
out.append("".join(f'<path d="M{X0 - 20} {py(k)}H{px(N_MAX) + 20}"/>' for k in range(-2, 3)))
out.append("</g>")
out.append(f'<path d="M{X0 - 20} {py(2.4)}V{py(-2.4)}" fill="none" stroke="{INK}"/>')
for n in range(1, N_MAX + 1):
    x, y = px(n), py(value(n))
    if allowed(n):
        out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{BLUE}"/>')
    else:
        out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="white" stroke="{RED}" stroke-width="2"/>')
        k = round(value(n))
        out.append(f'<path d="M{x} {y}V{py(k)}" stroke="{RED}" stroke-dasharray="2 2"/>')
    out.append(f'<text x="{x}" y="{py(-2.4) + 22}" text-anchor="middle">{n}</text>')
    label = f"{value(n):.2f}".replace("-", "−")
    out.append(f'<text x="{x}" y="{y - 12}" text-anchor="middle" font-size="10">{label}</text>')
out.append('<g text-anchor="end">')
for k in range(-2, 3):
    out.append(f'<text x="{X0 - 27}" y="{py(k) + 4}">{str(k).replace("-", "−")}</text>')
out.append("</g>")
out.append(f'<text x="{(X0 + px(N_MAX)) // 2}" y="{H - 12}" text-anchor="middle">'
           f'order n of the rotation (angle 2π/n)</text>')
out.append(f'<text transform="translate(22 {Y_MID}) rotate(-90)" text-anchor="middle">'
           f'2 cos(2π/n)</text>')
out.append(f'<circle cx="{px(5)}" cy="198" r="6" fill="{BLUE}"/>'
           f'<text x="{px(5) + 12}" y="202">integer: allowed</text>')
out.append(f'<circle cx="{px(5)}" cy="218" r="6" fill="white" stroke="{RED}" stroke-width="2"/>'
           f'<text x="{px(5) + 12}" y="222">not integer: forbidden</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
