"""Allowed values of J_z for j = 0, 1/2, 1, 3/2, 2, with the matrix elements of J_+.

Each column is one multiplet. The rungs are the 2j + 1 values of m; the number beside the gap
between two rungs is sqrt(j(j+1) - m(m+1)), the factor of J_+ (and of J_-) in units of hbar.
Triangles mark the length sqrt(j(j+1)) of the angular momentum, which the top rung never reaches.
Used by content/quantum-mechanics/angular-momentum/angular-momentum-algebra.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/angular-momentum/angular-momentum-ladders.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 400
NAMES = {0: "0", 1: "1/2", 2: "1", 3: "3/2", 4: "2"}   # twice the value -> label


def py(m):
    """J_z in units of hbar -> pixel row."""
    return 186 - m * 62


def name(two_m):
    return ("−" if two_m < 0 else "") + NAMES[abs(two_m)]


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
shapes, text = [f'<path d="M70 {py(2.6):.1f}V{py(-2.6):.1f}"/>',
                f'<path d="M70 {py(0)}H640" stroke-width="0.6" stroke-dasharray="2 4"/>'], []
for m in range(-2, 3):
    shapes.append(f'<path d="M70 {py(m)}h-4"/>')
    text.append(f'<text x="61" y="{py(m) + 4}" text-anchor="end">{name(2 * m)}</text>')
for two_j in range(5):
    j, x = two_j / 2, 125 + 112 * two_j
    half = two_j % 2 == 1
    color, dash = (RED, ' stroke-dasharray="9 3"') if half else (BLUE, "")
    for two_m in range(-two_j, two_j + 1, 2):
        m = two_m / 2
        shapes.append(f'<path d="M{x - 26} {py(m):.1f}h52" stroke="{color}" stroke-width="2.6"{dash}/>')
        if m == 0:
            shapes.append(f'<path d="M{x + 27} {py(0)}h14" stroke="#fff" stroke-width="12"/>')
        text.append(f'<text x="{x + 31}" y="{py(m) + 4:.1f}" fill="{color}">{name(two_m)}</text>')
        if two_m < two_j:
            ya, yb = py(m) - 4, py(m + 1) + 5
            shapes.append(f'<path d="M{x - 12} {ya:.1f}V{yb:.1f}m-4 6l4 -6l4 6"/>')
            if m == -0.5:
                shapes.append(f'<path d="M{x - 6} {py(0)}h38" stroke="#fff" stroke-width="12"/>')
            text.append(f'<text x="{x - 4}" y="{(ya + yb) / 2 + 4:.1f}">'
                        f'{sqrt(j * (j + 1) - m * (m + 1)):.3f}</text>')
    if two_j:
        for s in (1, -1):
            y = py(s * sqrt(j * (j + 1)))
            shapes.append(f'<path d="M{x - 6} {y - 5 * s:.1f}h12l-6 {5 * s}z" fill="{INK}"/>')
    text.append(f'<text x="{x}" y="372" text-anchor="middle">j = {NAMES[two_j]}</text>')
    text.append(f'<text x="{x}" y="389" text-anchor="middle" font-size="11">'
                f'{two_j + 1} state{"s" if two_j else ""}</text>')
out.append(f'<g fill="none" stroke="{INK}">' + "\n".join(shapes) + "</g>")
out += text
out.append(f'<text transform="translate(24 {py(0)}) rotate(-90)">'
           f'<tspan x="-62">eigenvalue of J</tspan><tspan font-size="9" dy="3">z</tspan><tspan dy="-3"> / ħ</tspan></text>')
out.append(f'<path d="M92 26h26" stroke="{BLUE}" stroke-width="2.6"/>'
           f'<text x="124" y="30">integer {it("j")}</text>')
out.append(f'<path d="M92 46h26" stroke="{RED}" stroke-width="2.6" stroke-dasharray="9 3"/>'
           f'<text x="124" y="50">half-integer {it("j")}</text>')
out.append(f'<path d="M99 62h12l-6 5z"/><text x="124" y="70">±√({it("j")}({it("j")}+1))</text>')
out.append(f'<path d="M105 93V79m-4 6l4 -6l4 6" fill="none" stroke="{INK}"/>'
           f'<text x="124" y="90">J₊, with its factor / ħ</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
