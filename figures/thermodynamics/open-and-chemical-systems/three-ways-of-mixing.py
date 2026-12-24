"""Three experiments with one mole of gas in each of two equal boxes, at the same temperature.

1: different gases, partition removed: entropy grows by 2R ln 2. 2: the same gas: no change.
3: different gases brought together into the volume of one box: no change (Gibbs' theorem).
Used by content/thermodynamics/open-and-chemical-systems/entropy-of-mixing.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/open-and-chemical-systems/three-ways-of-mixing.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    """Italic symbol with a subscript."""
    return f'{it(s)}<tspan font-size="11" dy="4">{i}</tspan><tspan dy="-4">\u200b</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def dot(x, y, color=INK, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def arrow(x0, y0, x1, y1, color=INK, width=1.6):
    """Straight arrow with a filled head at (x1, y1)."""
    a, n = atan2(y1 - y0, x1 - x0), 8
    head = " ".join(f"{x1 - n * cos(a + s):.1f},{y1 - n * sin(a + s):.1f}" for s in (-0.4, 0.4))
    return (line([(x0, y0), (x1 - 6 * cos(a), y1 - 6 * sin(a))], color, width)
            + f'<polygon points="{x1:.1f},{y1:.1f} {head}" fill="{color}"/>')


def save(parts, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
            f'stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *parts, "</svg>"]) + "\n",
                                                  encoding="utf-8")


import random

random.seed(4)
S, H = 78, 74                               # side and height of one box, pixels
out = []


def scatter(x, y, w, n, kind):
    """n molecules in the box (x, y, w, H): filled circles for gas A, open squares for gas B."""
    cols, rows = (4, 4) if w == S else (8, 4)
    cells = random.sample([(i, j) for i in range(cols) for j in range(rows)], n)
    for i, j in cells:
        cx = x + (i + 0.5) * w / cols + random.uniform(-3, 3)
        cy = y + (j + 0.5) * H / rows + random.uniform(-3, 3)
        draw(cx, cy, kind)


def draw(cx, cy, kind):
    if kind == "A":
        out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="3.6" fill="{BLUE}"/>')
    else:
        out.append(f'<rect x="{cx - 3:.0f}" y="{cy - 3:.0f}" width="6.4" height="6.4" fill="none" '
                   f'stroke="{RED}" stroke-width="1.7"/>')


def mixed(x, y, w, kinds):
    """The molecules in kinds, one per cell, in the box (x, y, w, H)."""
    cols, rows = (4, 4) if w == S else (8, 4)
    cells = random.sample([(i, j) for i in range(cols) for j in range(rows)], len(kinds))
    for (i, j), k in zip(cells, kinds):
        draw(x + (i + 0.5) * w / cols, y + (j + 0.5) * H / rows, k)


def box(x, y, w, wall=False):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{H}" fill="none" stroke="{INK}" stroke-width="2"/>')
    if wall:
        out.append(line([(x + w / 2, y), (x + w / 2, y + H)], width=3))


L, M = 36, 292                              # left edges of the boxes before and after
rows = [("AB", "1. Different gases, partition removed", "each gas doubles its volume",
         "Δ" + it("S") + " = 2" + it("R") + " ln 2 = 11.5 J/K"),
        ("AA", "2. Same gas, partition removed", "nothing changes", "Δ" + it("S") + " = 0"),
        ("AB", "3. Different gases put into one box", "each gas keeps its volume", "Δ" + it("S") + " = 0")]
for k, (kinds, title, why, result) in enumerate(rows):
    y = 26 + 112 * k
    out.append(text(L, y - 8, title, extra=' font-weight="bold"'))
    box(L, y, 2 * S, wall=True)
    scatter(L, y, S, 7, kinds[0])
    scatter(L + S, y, S, 7, kinds[1])
    out.append(arrow(L + 2 * S + 22, y + H / 2, M - 22, y + H / 2))
    w = S if k == 2 else 2 * S
    box(M, y, w)
    mixed(M, y, w, [c for c in kinds for _ in range(7)])
    out.append(text(474, y + H / 2 - 5, why))
    out.append(text(474, y + H / 2 + 15, result, GREEN if k else RED))
save(out, 660, 336)
