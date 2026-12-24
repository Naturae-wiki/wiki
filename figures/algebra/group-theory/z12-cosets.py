"""The cosets of the subgroup {0, 4, 8} in the clock group Z12.

The twelve elements 0, ..., 11 sit on a circle like the hours of a clock. The subgroup
H = {0, 4, 8} and its three other cosets 1 + H, 2 + H, 3 + H are each drawn as a triangle with
its own colour, dash pattern and marker shape: four disjoint sets of three elements, so
12 = 4 x 3, as Lagrange's theorem requires.
Used by content/algebra/group-theory/groups-and-subgroups.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/group-theory/z12-cosets.py
"""
from math import cos, sin, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 560, 340
CX, CY, R = 170, 170, 120
N, GEN = 12, 4
SUB = sorted({(GEN * k) % N for k in range(N)})          # {0, 4, 8}
COSETS = [sorted({(a + h) % N for h in SUB}) for a in range(N // len(SUB))]
STYLE = [(RED, "", "circle"), (BLUE, "8 4", "square"), (GREEN, "2 4", "triangle"),
         (OCHRE, "10 3 2 3", "diamond")]


def pos(k, r=R):
    """Pixel position of element k: 0 at the top, increasing clockwise."""
    a = 2 * pi * k / N
    return round(CX + r * sin(a)), round(CY - r * cos(a))


def marker(kind, x, y, c):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>'
    if kind == "square":
        return f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" fill="{c}"/>'
    if kind == "triangle":
        return f'<polygon points="{x},{y - 8} {x - 7},{y + 5} {x + 7},{y + 5}" fill="{c}"/>'
    return f'<polygon points="{x},{y - 8} {x + 7},{y} {x},{y + 8} {x - 7},{y}" fill="{c}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-opacity="0.35"/>']
for coset, (c, dash, _) in zip(COSETS, STYLE):
    pts = " ".join(f"{x},{y}" for x, y in map(pos, coset))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polygon points="{pts}" fill="none" stroke="{c}" stroke-width="2"{d}/>')
for coset, (c, _, kind) in zip(COSETS, STYLE):
    for k in coset:
        x, y = pos(k)
        out.append(marker(kind, x, y, c))
        lx, ly = pos(k, R + 22)
        out.append(f'<text x="{lx}" y="{ly + 5}" text-anchor="middle">{k}</text>')
# legend
out.append(f'<text x="350" y="60" font-size="14">cosets of H = {{{", ".join(map(str, SUB))}}}</text>')
for i, (coset, (c, dash, kind)) in enumerate(zip(COSETS, STYLE)):
    y = 100 + 44 * i
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M350 {y}H392" stroke="{c}" stroke-width="2"{d}/>')
    out.append(marker(kind, 371, y, c))
    name = "H" if i == 0 else f"{i} + H"
    out.append(f'<text x="404" y="{y + 5}">{name} = {{{", ".join(map(str, coset))}}}</text>')
out.append(f'<text x="350" y="{100 + 44 * 4}">{len(COSETS)} cosets × {len(SUB)} elements = {N}</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
