"""From normal epithelium to carcinoma in three hits, and the effect of clonal growth between hits.

Used by content/pathology/neoplasia/multistep-carcinogenesis.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/neoplasia/multistep-carcinogenesis.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 690, 446
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def box(x, y, w, h, lines, c=INK, fill="white", dash=False):
    """Rounded box with centred lines of text."""
    d = ' stroke-dasharray="5 3"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"{d}/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle")


FILL = {0: "#ffffff", 1: "#dbe5ec", 2: "#ecd9b0", 3: "#d9a79c"}


RECT, DOTS = {k: [] for k in FILL}, []


def cell(cx, cy, hits, w=16, h=26, ny=0):
    """Cell with as many dots in it as altered genes."""
    RECT[hits].append(f"M{cx - w // 2} {cy - h // 2}h{w}v{h}h-{w}z")
    for i in range(hits):
        DOTS.append(f"M{cx} {cy + ny + 6 * i - 3 * hits + 3}h0")


BASE = 150
panels = [(10, "Normal epithelium", ""), (180, "Small adenoma", "1 APC lost"), (350, "Large adenoma,", "2 KRAS on"), (520, "Carcinoma", "3 TP53 lost")]
for x, t, g in panels:
    title(x + 80, 20, t)
    text(x + 80, 214, g, "middle", INK, ' font-weight="bold"')
title(430, 36, "dysplasia")
for k, (x, t, g) in enumerate(panels):
    if k < 3:
        path(f"M{x} {BASE}h160", BLUE, 3)
    else:
        path(f"M{x} {BASE}h46M{x + 112} {BASE}h48", BLUE, 3)
    for i in range(10):
        cell(x + 8 + 16 * i, BASE - 15, 0 if k == 0 or not 2 <= i <= 7 else k)
    if k == 1:
        for i in range(4):
            cell(x + 56 + 16 * i, BASE - 42, 1)
    if k >= 2:
        for r, (a, n) in enumerate(((2, 6), (2, 6), (3, 4))):
            for i in range(n):
                cell(x + 8 + 16 * (a + i), BASE - 41 - 21 * r, k, 15 - (i + r) % 2, 20 - 3 * ((i * r) % 2))
    if k == 3:
        for dx, dy in ((58, 14), (76, 12), (95, 15), (66, 35), (88, 36)):
            cell(x + dx, BASE + dy, 3, 15, 18)
arrow(172, 135, 179, 135)
text(12, 170, "basement membrane", "start", BLUE)
text(12, 234, "each dot in a cell is one altered gene; the three genes are a typical order, not a fixed one")
for k, c in FILL.items():
    path("".join(RECT[k]), INK, 1, c)
path("".join(DOTS), INK, 4.6, "none", ' stroke-linecap="round"')
path("M10 244H680", INK, 1)
title(12, 264, "Why growth between the hits matters (model of the worked example)", "start")
# bars, log scale
N, K, T, G = 1e8, 1e-6, 20, 1000  # cells at risk, chance per cell and year, years per stage, clone size
u = K * T
grow = [N * u, N * u * G * u, N * u * G * u * G * u]
flat = [N * u, N * u * u, N * u**3]
from math import log10
X1 = lambda v: round(250 + 37 * (log10(v) + 7))
for d in range(-6, 5, 2):
    path(f"M{X1(10**d)} 276V398", INK, 0.6, "none", ' stroke-dasharray="2 4"' if d else "")
    text(X1(10**d), 414, {-6: "1 in a million", 0: "1", -2: "0.01", 2: "100", 4: "10 000", -4: "0.0001"}[d], "middle")
lab = lambda v: f"{v:.0f}" if v >= 2 else (f"{v:.2g}" if v > 1e-3 else f"{v * 1e7:.0f} in 10 million")
for i in range(3):
    y = 282 + 40 * i
    text(12, y + 17, f"cells with {i + 1} hit{'s' if i else ''}, year {20 * (i + 1)}")
    for v, c, dy in ((grow[i], RED, 0), (flat[i], BLUE, 16)):
        w = X1(v) - 250
        o.append(f'<rect x="250" y="{y + dy}" width="{w}" height="13" fill="{c}" fill-opacity="{0.85 if dy == 0 else 0.35}" stroke="{c}"/>')
        text(250 + w + 6, y + dy + 11, lab(v), "start", c)
text(12, 436, "expected number of cells, log scale. Dark bars: each hit cell first grows into 1000. Pale bars: it stays single.")
print(grow, flat)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
