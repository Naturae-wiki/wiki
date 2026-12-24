"""Counting the product states of j1 = 2 and j2 = 1 by their total M = m1 + m2.

Left: the (2 j1 + 1)(2 j2 + 1) = 15 uncoupled states as a grid in the (m1, m2) plane, with the
diagonals of constant M drawn through them. Right: the number of states on each diagonal,
stacked as one row per multiplet J = 3, 2, 1, which is how the counting fixes the allowed J.
Used by content/algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/clebsch-gordan-state-counting.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
J1, J2 = 2, 1
W, H = 660, 300
S = 48                       # grid spacing, left plot
X0, Y0 = 186, 150            # pixel of (m1, m2) = (0, 0)
MS = range(-(J1 + J2), J1 + J2 + 1)
states = [(m1, m2) for m1 in range(-J1, J1 + 1) for m2 in range(-J2, J2 + 1)]
count = {M: sum(1 for m1, m2 in states if m1 + m2 == M) for M in MS}
Js = list(range(J1 + J2, abs(J1 - J2) - 1, -1))
assert sum(2 * J + 1 for J in Js) == len(states) == 15
# Each multiplet: colour, marker shape (colour is never the only cue).
STYLE = {3: (RED, "circle"), 2: (BLUE, "square"), 1: (GREEN, "triangle")}


def gx(m1):
    return X0 + m1 * S


def gy(m2):
    return Y0 - m2 * S


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    """Italic symbol with a subscript digit, as one italic run (cairosvg spacing)."""
    return f'<tspan font-style="italic">{s}{"₀₁₂"[i]}</tspan>'


def minus(v):
    return str(v).replace("-", "−")


def marker(kind, x, y, color, r=6):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - r + 1}" y="{y - r + 1}" width="{2 * r - 2}" height="{2 * r - 2}" fill="{color}"/>'
    return f'<polygon points="{x},{y - r - 1} {x - r},{y + r - 2} {x + r},{y + r - 2}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# --- Left: grid and diagonals ---
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{gx(-J1) - 30} {Y0}H{gx(J1) + 30}M{X0} {gy(J2) - 34}V{gy(-J2) + 34}" stroke-width="0.8"/>')
diag = ""
for M in MS:
    # line m1 + m2 = M, across m2 from -1.5 to 1.5
    a = max(-J2 - 0.5, M - J1 - 0.6)   # clip to the grid: |m1| <= J1 + 0.6
    b = min(J2 + 0.5, M + J1 + 0.6)
    diag += f"M{gx(M - a):.0f} {gy(a):.0f}L{gx(M - b):.0f} {gy(b):.0f}"
out.append(f'<path d="{diag}" stroke-dasharray="4 4" stroke-width="0.9"/>')
out.append("</g>")
for m1, m2 in states:
    out.append(f'<circle cx="{gx(m1)}" cy="{gy(m2)}" r="5" fill="{INK}"/>')
out.append('<g text-anchor="middle">')
for m1 in range(-J1, J1 + 1):
    out.append(f'<text x="{gx(m1)}" y="{gy(-J2) + 58}">{minus(m1)}</text>')
out.append(f'<text x="{gx(J1) + 40}" y="{gy(-J2) + 58}">{sub("m", 1)}</text>')
out.append(f'<text x="{X0}" y="{gy(J2) - 46}">{sub("m", 2)}</text>')
out.append("</g>")
for m2 in range(-J2, J2 + 1):
    out.append(f'<text x="{gx(-J1) - 34}" y="{gy(m2) + 4}" text-anchor="end">{minus(m2)}</text>')
# M labels at the lower end of each diagonal
for M in MS:
    a = max(-J2 - 0.5, M - J1 - 0.6)
    out.append(f'<text x="{gx(M - a) + 4:.0f}" y="{gy(a) + 12:.0f}" font-size="10" text-anchor="middle">{minus(M)}</text>')
out.append(f'<text x="{gx(-J1 + 0.5) - 12:.0f}" y="{gy(-J2 - 0.5) + 12:.0f}" font-size="10" text-anchor="end">{it("M")} =</text>')
# --- Right: stacked counts ---
XR, YR, D = 446, 240, 28   # origin and spacing of the bar plot
out.append(f'<path d="M{XR - 18} {YR + 12}H{XR + 6 * D + 18}" stroke="{INK}" fill="none"/>')
for i, M in enumerate(MS):
    x = XR + i * D
    out.append(f'<text x="{x}" y="{YR + 28}" text-anchor="middle">{minus(M)}</text>')
    level = 0
    for J in Js:
        if abs(M) <= J:
            color, kind = STYLE[J]
            out.append(marker(kind, x, YR - level * 26, color))
            level += 1
    assert level == count[M]
out.append(f'<text x="{XR + 3 * D - 62}" y="{YR + 48}">total {it("M")} = {sub("m", 1)} + {sub("m", 2)}</text>')
for k, J in enumerate(Js):
    color, kind = STYLE[J]
    y = 40 + k * 22
    out.append(marker(kind, XR + 10, y - 4, color))
    out.append(f'<text x="{XR + 24}" y="{y}">{it("J")} = {J}: {2 * J + 1} states</text>')
out.append(f'<text x="{XR - 20}" y="16">states per diagonal, one row per {it("J")}</text>')
out.append(f'<text x="20" y="16">{sub("j", 1)} = {J1}, {sub("j", 2)} = {J2}: 15 product states</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
