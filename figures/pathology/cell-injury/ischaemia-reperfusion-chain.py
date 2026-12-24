"""Ischaemia and reperfusion: how each phase loads the cell with calcium and opens mitochondrial pores.

Used by content/pathology/cell-injury/ischaemic-and-reperfusion-injury.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/cell-injury/ischaemia-reperfusion-chain.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 690, 435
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


PALE = "#f3ead9"
o.append(f'<rect x="10" y="10" width="325" height="292" rx="8" fill="{BLUE}" fill-opacity="0.07"/>')
o.append(f'<rect x="355" y="10" width="325" height="292" rx="8" fill="{RED}" fill-opacity="0.07"/>')
title(172, 30, "Ischaemia: no flow", "middle", BLUE)
title(517, 30, "Reperfusion: flow returns", "middle", RED)
box(92, 42, 160, 26, ["no oxygen: ATP falls"], BLUE)
arrow(130, 68, 90, 94, BLUE)
arrow(214, 68, 254, 94, BLUE)
box(22, 94, 140, 40, ["sodium pump", "slows"], BLUE)
box(182, 94, 142, 40, ["lactic acid: H⁺", "leaves, Na⁺ enters"], BLUE)
arrow(92, 134, 130, 160, BLUE)
arrow(253, 134, 214, 160, BLUE)
box(92, 160, 160, 26, ["Na⁺ builds up inside"], BLUE)
arrow(172, 186, 172, 210, BLUE)
box(52, 210, 240, 40, ["Na⁺/Ca²⁺ exchanger expels less", "Ca²⁺, then lets Ca²⁺ in"], BLUE)
text(172, 276, "succinate and hypoxanthine", "middle", INK)
text(172, 291, "accumulate, waiting for oxygen", "middle", INK)
box(367, 42, 142, 56, ["O₂ meets succinate:", "burst of reactive", "oxygen species"], RED)
box(527, 42, 142, 56, ["acid washed out:", "still more Na⁺ in", "for H⁺ out"], RED)
box(367, 142, 142, 56, ["neutrophils arrive,", "small vessels plug:", "no-reflow"], RED)
box(527, 142, 142, 40, ["more Ca²⁺ in"], RED)
arrow(598, 98, 598, 142, RED)
arrow(438, 98, 438, 142, RED)
# to the pore
arrow(172, 302, 260, 336, BLUE)
path("M509 78H518V300", RED, 1.8)
arrow(518, 300, 518, 336, RED)
path("M598 182V356", RED, 1.8)
arrow(598, 356, 541, 356, RED)
box(200, 336, 340, 40, ["Ca²⁺ and oxidants open the permeability", "transition pore of the mitochondria"], INK, PALE)
arrow(370, 376, 370, 398)
box(174, 398, 392, 26, ["no gradient, no ATP even with oxygen: the cell dies"], INK)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
