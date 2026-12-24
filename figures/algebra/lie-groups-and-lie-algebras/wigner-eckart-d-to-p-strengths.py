"""Relative strengths of the dipole lines between the sublevels of a d level (l = 2) and a p level (l = 1).

By the Wigner-Eckart theorem the strength of the line m -> m' = m + q is proportional to the
squared Clebsch-Gordan coefficient <2 m; 1 q | 1 m'>^2, computed here from the closed formula for
coupling to J = j1 - 1 (j2 = 1). Line width grows with strength; the dash pattern marks q.
The totals from each upper sublevel (3/5) and into each lower sublevel (1) are printed.
Used by content/algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/wigner-eckart-d-to-p-strengths.py
"""
from fractions import Fraction as F
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 300
XC, DX = 330, 104          # centre column and spacing between m columns
YU, YL = 62, 232           # rows of the upper (l = 2) and lower (l = 1) levels


def cg2(j1, m1, m2):
    """<j1 m1; 1 m2 | j1-1, m1+m2>^2 (standard table for coupling with spin 1, J = j1 - 1)."""
    M = m1 + m2
    J = j1 - 1
    if m2 == 1:
        return F((j1 - M) * (j1 - M + 1), 2 * j1 * (2 * j1 + 1))
    if m2 == 0:
        return F((j1 - M) * (j1 + M), j1 * (2 * j1 + 1))
    return F((j1 + M + 1) * (j1 + M), 2 * j1 * (2 * j1 + 1))


lines = [(m, q, m + q, cg2(2, m, q)) for m in range(-2, 3) for q in (-1, 0, 1) if abs(m + q) <= 1]
up = {m: sum(s for mm, _, _, s in lines if mm == m) for m in range(-2, 3)}
low = {mp: sum(s for _, _, p, s in lines if p == mp) for mp in range(-1, 2)}
assert all(v == F(3, 5) for v in up.values()) and all(v == 1 for v in low.values())
STY = {0: (INK, ""), 1: (BLUE, "8 4"), -1: (RED, "2 3")}


def minus(v):
    return str(v).replace("-", "−")


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def mlabel(x, y, prime, value):
    """'m = value' centred near x, built from two anchored pieces (cairosvg and italic tspans)."""
    return (f'<text x="{x - 6}" y="{y}" text-anchor="end" font-style="italic">m{prime}</text>'
            f'<text x="{x - 2}" y="{y}" text-anchor="start">= {value}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<g stroke="{INK}" stroke-width="3">')
for m in range(-2, 3):
    out.append(f'<path d="M{XC + m * DX - 26} {YU}h52"/>')
for m in range(-1, 2):
    out.append(f'<path d="M{XC + m * DX - 26} {YL}h52"/>')
out.append("</g>")
labels = []
for m, q, mp, s in lines:
    x1, x2 = XC + m * DX + 8 * q, XC + mp * DX - 8 * q
    color, dash = STY[q]
    width = 1 + round(8 * float(s))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x1} {YU + 2}L{x2} {YL - 2}" stroke="{color}" stroke-width="{width}"{style}/>')
    # label centred on the line on a white patch: q = +1 near the top, q = -1 near the bottom
    t = {1: 0.25, 0: 0.5, -1: 0.75}[q]
    lx = round(x1 + t * (x2 - x1))
    ly = round(YU + t * (YL - YU))
    labels.append(f'<rect x="{lx - 17}" y="{ly - 9}" width="34" height="16" fill="white"/>')
    labels.append(f'<text x="{lx}" y="{ly + 4}" fill="{color}" text-anchor="middle">{s}</text>')
out.extend(labels)
out.append('<g text-anchor="middle">')
for m in range(-2, 3):
    out.append(mlabel(XC + m * DX, YU - 26, "", minus(m)))
    out.append(f'<text x="{XC + m * DX}" y="{YU - 10}" font-size="10">total {up[m]}</text>')
for m in range(-1, 2):
    out.append(mlabel(XC + m * DX, YL + 20, "′", minus(m)))
    out.append(f'<text x="{XC + m * DX}" y="{YL + 34}" font-size="10">total {low[m]}</text>')
out.append("</g>")
out.append(f'<text x="14" y="{YU + 4}">{it("d")}, {it("l")} = 2</text>')
out.append(f'<text x="14" y="{YL + 4}">{it("p")}, {it("l")} = 1</text>')
# legend
lg = [(0, "Δm = 0 (q = 0)"), (1, "Δm = +1"), (-1, "Δm = −1")]
for k, (q, text) in enumerate(lg):
    color, dash = STY[q]
    style = f' stroke-dasharray="{dash}"' if dash else ""
    y = 288
    x = 120 + k * 150
    out.append(f'<path d="M{x} {y}h34" stroke="{color}" stroke-width="3"{style}/>')
    out.append(f'<text x="{x + 42}" y="{y + 4}">{text}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
