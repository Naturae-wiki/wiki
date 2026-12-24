"""Four cellular adaptations: size, number and type of cells compared with normal tissue.

Top: a row of normal cells and its three quantitative changes, with the tissue mass (number of cells
times mean cell mass) computed from the drawing. Bottom: metaplasia of airway epithelium.
Used by content/pathology/cell-injury/cellular-adaptations-to-stress.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/cell-injury/cell-adaptations.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 690, 420
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def cells(cx, cy, cols, rows, w, h, c):
    x0, y0 = cx - cols * w // 2, cy - rows * h // 2
    for i in range(cols):
        for j in range(rows):
            o.append(f'<rect x="{x0 + i * w}" y="{y0 + j * h}" width="{w}" height="{h}" rx="4" fill="{c}" fill-opacity="0.2" stroke="{INK}"/>')
            o.append(f'<ellipse cx="{x0 + i * w + w // 2}" cy="{y0 + j * h + h // 2}" rx="4" ry="4" fill="{BLUE}"/>')


BASE_W, BASE_H, BASE_N = 26, 30, 8
PANELS = [  # centre x, name, what changes, cols, rows, cell w, cell h, colour
    (85, "Normal", "steady state", 4, 2, 26, 30, INK),
    (258, "Hypertrophy", "bigger cells", 4, 2, 36, 40, RED),
    (433, "Hyperplasia", "more cells", 5, 3, 26, 30, OCHRE),
    (605, "Atrophy", "smaller cells", 4, 2, 18, 22, GREEN),
]
for cx, name, what, cols, rows, w, h, c in PANELS:
    n, m = cols * rows, (w * h) / (BASE_W * BASE_H)
    cells(cx, 95, cols, rows, w, h, c)
    text(cx, 20, name, 'text-anchor="middle" font-weight="bold" font-size="14"')
    text(cx, 37, what, 'text-anchor="middle" font-style="italic"')
    text(cx, 164, f"{n} cells × {m:.1f}", 'text-anchor="middle"')
    text(cx, 180, f"tissue = {n * m / BASE_N:.1f} × normal", 'text-anchor="middle"')

o.append(f'<path d="M10 200H680" stroke="{INK}" stroke-width="0.6" stroke-dasharray="3 3"/>')
text(345, 222, "Metaplasia: one mature cell type is replaced by another", 'text-anchor="middle" font-weight="bold" font-size="14"')
TOP, BM = 262, 362
# ciliated columnar epithelium with goblet cells
for j in range(7):
    x = 20 + 32 * j
    o.append(f'<path d="M{x} {TOP}h32L{x + 28} {BM}h-24z" fill="{BLUE}" fill-opacity="0.12" stroke="{INK}"/>')
    o.append(f'<ellipse cx="{x + 16}" cy="{328 if j % 2 else 316}" rx="5" ry="8" fill="{BLUE}"/>')
    if j in (2, 5):
        o.append(f'<path d="M{x + 5} {TOP + 2}h22l-3 32q-8 8 -16 0z" fill="{OCHRE}" fill-opacity="0.6" stroke="{INK}"/>')
    else:
        o.append(f'<path d="{"".join(f"M{x + 5 + 5 * k} {TOP}q1 -9 4 -14" for k in range(5))}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
# squamous epithelium
for y, h, n in ((262, 14, 4), (276, 18, 5), (294, 30, 8), (324, 38, 10)):
    w = 224 / n
    for j in range(n):
        a, b = round(446 + w * j), round(446 + w * (j + 1))
        o.append(f'<rect x="{a}" y="{y}" width="{b - a}" height="{h}" rx="{min(7, h // 2)}" fill="{RED}" fill-opacity="0.13" stroke="{INK}"/>')
        o.append(f'<ellipse cx="{(a + b) // 2}" cy="{y + h // 2}" rx="5" ry="{3 if h < 20 else 5}" fill="{BLUE}"/>')
for x in (20, 446):
    o.append(f'<path d="M{x} {BM + 2}h224" stroke="{INK}" stroke-width="3"/>')
o.append(f'<path d="M258 298H430" stroke="{INK}" stroke-width="1.8" marker-end="url(#a)"/>')
text(344, 289, "chronic smoke", 'text-anchor="middle"')
o.append(f'<path d="M430 330H258" stroke="{INK}" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#a)"/>')
text(344, 348, "may revert when", 'text-anchor="middle"')
text(344, 363, "the irritant stops", 'text-anchor="middle"')
text(132, 384, "ciliated columnar airway lining", 'text-anchor="middle"')
text(132, 400, "cilia and mucus (ochre) clear the airway", 'text-anchor="middle" font-size="11"')
text(558, 384, "stratified squamous lining", 'text-anchor="middle"')
text(558, 400, "tougher, but no cilia and no mucus", 'text-anchor="middle" font-size="11"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
