"""Counting argument for adding j1 = 2 and j2 = 1.

Left: the 15 product states as points (m1, m2); dashed diagonals join points with the same
M = m1 + m2. Right: the same number of states at each M, sorted into the multiplets
J = 3, 2, 1 allowed by the triangle rule.
Used by content/quantum-mechanics/angular-momentum/addition-of-angular-momenta.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/angular-momentum/addition-states-and-ladders.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
J1, J2 = 2, 1
W, H = 680, 310
MULTIPLETS = [(3, RED, ""), (2, BLUE, "9 4"), (1, GREEN, "3 3")]  # J, colour, dashes
LADDER_X = {3: 480, 2: 545, 1: 610}


def gx(m1):
    return 180 + 54 * m1


def gy(m2):
    return 150 - 54 * m2


def ly(m):
    """Right panel: pixel row of the rung M."""
    return 150 - 33 * m


def sgn(m):
    return "0" if m == 0 else f"{m:+d}".replace("-", "−")


states = [(a, b) for a in range(-J1, J1 + 1) for b in range(-J2, J2 + 1)]
count = {m: sum(a + b == m for a, b in states) for m in range(-J1 - J2, J1 + J2 + 1)}
assert all(count[m] == sum(j >= abs(m) for j, *_ in MULTIPLETS) for m in count)

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# Left: axes, diagonals, points
o.append(f'<path d="M40 {gy(0)}H322M{gx(0)} 262V58" stroke="{INK}" stroke-width="0.8" opacity="0.5"/>')
for m in count:
    pts = [(a, b) for a, b in states if a + b == m]
    a0, b0 = min(pts)     # upper left end of the diagonal
    a1, b1 = max(pts)     # lower right end
    o.append(f'<path d="M{gx(a0) - 17} {gy(b0) - 17}L{gx(a1) + 14} {gy(b1) + 14}" stroke="{INK}" '
             'stroke-dasharray="4 3"/>')
    o.append(f'<text x="{gx(a0) - 21}" y="{gy(b0) - 21}" text-anchor="middle" font-size="11">'
             f'{sgn(m)}</text>')
for a, b in states:
    o.append(f'<circle cx="{gx(a)}" cy="{gy(b)}" r="5" fill="{INK}"/>')
o.append(f'<text x="326" y="{gy(0) + 4}">m₁</text>')
o.append(f'<text x="{gx(0)}" y="277" text-anchor="middle">m₂</text>')
o.append('<text x="180" y="18" text-anchor="middle">product states, sorted by '
         'M = m₁ + m₂</text>')
o.append('<text x="180" y="300" text-anchor="middle">5 × 3 = 15 points</text>')
# Right: ladders
o.append('<text x="535" y="18" text-anchor="middle">total states, sorted by J</text>')
o.append('<text x="385" y="38" text-anchor="middle">M</text>')
o.append('<text x="424" y="38" text-anchor="middle">states</text>')
for m, n in count.items():
    o.append(f'<text x="385" y="{ly(m) + 4}" text-anchor="middle">{sgn(m)}</text>')
    o.append(f'<text x="424" y="{ly(m) + 4}" text-anchor="middle">{n}</text>')
for j, col, dash in MULTIPLETS:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    x = LADDER_X[j]
    path = "".join(f"M{x - 22} {ly(m)}h44" for m in range(-j, j + 1))
    o.append(f'<path d="{path}" stroke="{col}" stroke-width="3"{d}/>')
    o.append(f'<text x="{x}" y="275" text-anchor="middle" fill="{col}">J = {j}</text>')
o.append('<text x="535" y="300" text-anchor="middle">7 + 5 + 3 = 15 rungs</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
