"""Second-order two-point diagrams of phi^4 theory: one reducible, two one-particle irreducible.

Used by content/quantum-field-theory/functional-integral/effective-action.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/functional-integral/irreducible-diagrams.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 190
Y = 118  # row of the external lines


def ext(x1, x2):
    return f'<path d="M{x1} {Y}H{x2}" stroke-dasharray="2 4"/>'


def ring(x, y, r=20):
    return f'<circle cx="{x}" cy="{y}" r="{r}"/>'


def dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}" stroke="none"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">',
       f'<g fill="none" stroke="{INK}" stroke-width="2">']
# Chain: vertices at x = 75 and 155.
out += [ext(25, 75), ext(155, 205), ring(75, Y - 20), ring(155, Y - 20)]
out.append(f'<path d="M75 {Y}H155" stroke="{RED}"/><path d="M108 {Y + 16}L122 {Y - 16}" stroke="{RED}" stroke-width="3"/>')
# Double loop: vertex on the line, second vertex on top of the first loop.
out += [ext(280, 340), ext(340, 400), ring(340, Y - 20), ring(340, Y - 60)]
# Sunset: vertices at x = 530 and 600.
out += [ext(480, 530), ext(600, 650), ring(565, Y, 35), f'<path d="M530 {Y}H600"/>', "</g>"]
out += [dot(75, Y), dot(155, Y), dot(340, Y), dot(340, Y - 40), dot(530, Y), dot(600, Y)]
out.append(f'<text x="115" y="{Y + 34}" fill="{RED}">cut here</text>')
for x, a, c in ((115, "chain: reducible", RED), (340, "double loop: irreducible", BLUE), (565, "sunset: irreducible", BLUE)):
    out.append(f'<text x="{x}" y="180" font-size="13" fill="{c}">{a}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
