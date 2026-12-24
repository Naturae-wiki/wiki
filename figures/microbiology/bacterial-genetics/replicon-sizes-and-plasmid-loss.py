"""Sizes of bacterial DNA molecules, and loss of a plasmid that is shared out at random.

Left: published size ranges on a logarithmic axis. Right: calculated fraction of cells that still carry a
plasmid with 2n copies in the dividing cell, each copy going to either daughter with probability 1/2.

Used by content/microbiology/bacterial-genetics/bacterial-genome-and-plasmids.md.

Writes a small hand-built SVG next to this script.
Run: python figures/microbiology/bacterial-genetics/replicon-sizes-and-plasmid-loss.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 300
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, extra=""):
    o.append(f'<rect x="{round(x)}" y="{round(y)}" width="{round(w)}" height="{round(h)}" fill="{fill}" stroke="{c}" '
             f'stroke-width="{sw}"{extra}/>')


def sx(bp):
    return 24 + round(290 * (log10(bp) - 2.5) / 5)


title(20, 24, "Size of the DNA molecules")
for e, t in ((3, "1 kb"), (4, "10 kb"), (5, "100 kb"), (6, "1 Mb"), (7, "10 Mb")):
    path(f"M{sx(10**e)} 40V250", INK, 0.5, extra=' stroke-dasharray="3 3"')
    text(sx(10**e), 268, t, "middle")
text(165, 288, "base pairs (logarithmic scale)", "middle")
for y, name, lo, hi, c in ((66, "plasmids", 744, 2.58e6, OCHRE), (160, "whole genomes", 112091, 14782125, BLUE)):
    rect(sx(lo), y, sx(hi) - sx(lo), 22, "white", c, 2.5)
    text(sx(lo) if c == OCHRE else sx(hi), y - 7, name, "start" if c == OCHRE else "end", c, ' font-weight="bold"')
for v, y, t, a in ((8e4, 66, "mean of 4602 plasmids, 80 kb", "middle"), (4.6e6, 160, "E. coli, 4.6 Mb", "end")):
    path(f"M{sx(v)} {y}v34", RED, 3)
    text(sx(v) + (12 if a == "end" else 0), y + 50, t, a, RED)

title(370, 24, "Cells that still carry the plasmid")
GX, GY, GW, GH = 400, 250, 250, 200


def gp(g, f):
    return f"{GX + round(GW * g / 50)} {GY - round(GH * f)}"


for f in (0, 25, 50, 75, 100):
    path(f"M{GX} {GY - 2 * f}h{GW}", INK, 1.5 if f == 0 else 0.5, extra="" if f == 0 else ' stroke-dasharray="3 3"')
    text(GX - 6, GY - 2 * f + 4, f"{f} %", "end")
for g in range(0, 51, 10):
    text(GX + 5 * g, 268, g, "middle")
text(525, 288, "generations of the population", "middle")
for n, c, d, x, y in ((1, RED, "2 4", 450, 236), (2, OCHRE, "8 4", 494, 166), (3, BLUE, "10 3 2 3", 585, 122), (5, GREEN, "", 560, 72)):
    keep = 1 - 4.0**-n                       # factor per generation: 1 - 2^(1-2n)/2
    path("M" + "L".join(gp(g, keep**g) for g in range(0, 51, 2)), c, 2.5, extra=f' stroke-dasharray="{d}"' if d else "")
    text(x, y, f"{2 * n} copies", c=c, extra=' font-weight="bold"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
