"""All complete pairings for four fields at distinct points, and for phi(x) phi(y) phi(z)^4.

Top: the 3 ways to pair four points. Bottom: the 15 pairings of six fields, four of them at the
same point z, fall into two classes; the script checks
the counts by enumeration.
Used by content/quantum-field-theory/interactions/wicks-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/interactions/wick-pairings.py
"""
from collections import Counter
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 640, 330


def pairings(items):
    """Every way to split a list of even length into unordered pairs."""
    if not items:
        yield []
        return
    for i in range(1, len(items)):
        for rest in pairings(items[1:i] + items[i + 1:]):
            yield [(items[0], items[i])] + rest


four = list(pairings([0, 1, 2, 3]))
direct = Counter((0, 1) in p for p in pairings(list(range(6))))
assert len(four) == 3 and direct[True] == 3 and direct[False] == 12

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'text-anchor="middle">']
lines, dots, text = [], [], []


def dot(x, y, label, dx, dy):
    dots.append(f'<circle cx="{x}" cy="{y}" r="4.5"/>')
    text.append(f'<text x="{x + dx}" y="{y + dy}">{label}</text>')


# --- Top row: four points ---
text.append(f'<text x="{W / 2:.0f}" y="18">four fields at four points: 3 pairings</text>')
for k, pairs in enumerate(four):
    x0, y0, s = 82 + 200 * k, 48, 74
    pos = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]
    for a, b in pairs:
        lines.append(f'<path d="M{pos[a][0]} {pos[a][1]}L{pos[b][0]} {pos[b][1]}" stroke="{BLUE}"/>')
    for n, (x, y) in enumerate(pos):
        dot(x, y, n + 1, -14 if n in (0, 3) else 14, 5)
    if k < 2:
        text.append(f'<text x="{x0 + 137}" y="{y0 + 43}" font-size="18">+</text>')
out.append(f'<path d="M30 152H{W - 30}" stroke="{INK}" stroke-width="0.6"/>')
# --- Bottom row: x, y and four fields at z ---
text.append(f'<text x="{W / 2:.0f}" y="176">two fields at x, y and four at '
            f'z: 3 + 12 = 15 pairings</text>')
cx, cy = 170, 236
lines.append(f'<path d="M{cx - 90} {cy + 42}H{cx + 90}" stroke="{BLUE}"/>')
lines.append(f'<path d="M{cx} {cy - 12}c-60 -42 -60 42 0 0c60 -42 60 42 0 0" stroke="{RED}" '
             f'stroke-dasharray="6 3"/>')
dot(cx - 90, cy + 42, "x", -14, 4)
dot(cx + 90, cy + 42, "y", 14, 4)
dot(cx, cy - 12, "z", 0, 22)
text.append(f'<text x="{cx}" y="{cy + 80}">3 pairings: x joined to y</text>')
cx = 470
lines.append(f'<path d="M{cx - 90} {cy + 42}H{cx + 90}" stroke="{BLUE}"/>')
lines.append(f'<path d="M{cx} {cy + 42}c-52 -66 52 -66 0 0" stroke="{RED}" '
             f'stroke-dasharray="6 3"/>')
dot(cx - 90, cy + 42, "x", -14, 4)
dot(cx + 90, cy + 42, "y", 14, 4)
dot(cx, cy + 42, "z", 0, 20)
text.append(f'<text x="{cx}" y="{cy + 80}">12 pairings: x and y joined to z</text>')

out += ['<g fill="none" stroke-width="2.2">', *lines, "</g>", *dots, *text, "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
