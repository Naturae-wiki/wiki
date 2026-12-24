"""Normal tissue, hyperplasia and a neoplasm in tissue that is a mosaic for X-chromosome inactivation.

Filled cells keep the maternal X active, open cells with a dot the paternal X. The mosaic is drawn at
random (fixed seed); the neoplasm is given a single type because it descends from one cell. The
counts printed under each panel are counted by the script.

Used by content/pathology/neoplasia/neoplasia-and-tumour-nomenclature.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/neoplasia/clonal-and-polyclonal-growth.py
"""
import random
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 330
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5, extra=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)

random.seed(11)
R = 11


for k, (f, st, w) in {"m": (BLUE, INK, 1.2), "p": ("white", INK, 1.2), "t": (BLUE, RED, 3)}.items():
    dot = f'<circle r="2" fill="{INK}"/>' if k == "p" else ""
    o.append(f'<defs><g id="{k}"><circle r="{R}" fill="{f}" stroke="{st}" stroke-width="{w}"/>{dot}</g></defs>')


def cell(x, y, k):
    o.append(f'<use href="#{k}" x="{x}" y="{y}"/>')


def grid(x0, cols, rows, y0, single=lambda x, y: False):
    n = [0, 0, 0]
    for j in range(rows):
        for i in range(cols):
            x, y = x0 + 23 * i + (12 if j % 2 else 0), y0 + 20 * j
            if single(x, y):
                cell(x, y, "t")
                n[2] += 1
            else:
                t = random.random() < 0.5
                cell(x, y, "pm"[t])
                n[t] += 1
    return n


title(110, 26, "Normal tissue")
title(340, 26, "Hyperplasia")
title(570, 26, "Neoplasm")
a = grid(62, 5, 5, 105)
b = grid(248, 8, 9, 65)
c = grid(478, 8, 9, 65, lambda x, y: (x - 565) ** 2 + (y - 145) ** 2 < 62 ** 2)
text(110, 262, f"{a[1]} filled, {a[0]} open", "middle")
text(340, 262, f"{b[1]} filled, {b[0]} open", "middle")
text(570, 262, f"red outline: {c[2]} filled, 0 open", "middle", RED)
text(110, 282, "a mosaic", "middle")
text(340, 282, "more cells, still a mosaic", "middle")
text(570, 282, "all from one cell: clonal", "middle")
circle(150, 312, 8, BLUE)
text(164, 316, "maternal X active")
circle(370, 312, 8)
circle(370, 312, 2, INK)
text(384, 316, "paternal X active")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
