"""The four types of hypersensitivity: who recognises what, and when the reaction appears.

Onset ranges as given by the two reviews cited on the page (type II 2 to 24 h; drug reactions of
type III 1 to 3 weeks and of type IV 2 to 7 days); type I drawn from 1 minute to 1 hour, Warrington 2018 gives minutes to hours.
Used by content/immunology/immune-disorders/hypersensitivity.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immune-disorders/four-hypersensitivity-types.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 430
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, c=INK, anchor="start", bold=False, size=11):
    o.append(f'<text x="{x}" y="{y}"' + (f' fill="{c}"' if c != INK else "")
             + (f' text-anchor="{anchor}"' if anchor != "start" else "")
             + (' font-weight="bold"' if bold else "") + (f' font-size="{size}"' if size != 11 else "") + f'>{s}</text>')


def path(d, c=INK, w=1.6, dash="", fill="none", arrow=False):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "")
             + (' marker-end="url(#a)"' if arrow else "") + "/>")


def box(x, y, w, h, c, op=0.1):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.5"/>')


def cell(x, y, r, c, op=0.18):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.6"/>')


def ab(x, y, c=BLUE, up=True, s=1):
    """A Y-shaped antibody; (x, y) is the foot of the stem, arms point up (or down)."""
    k = -s if up else s
    path(f"M{x} {y}V{y + 9 * k}M{x} {y + 9 * k}L{x - 7 * s} {y + 17 * k}M{x} {y + 9 * k}L{x + 7 * s} {y + 17 * k}", c, 2.2)


X = (8, 176, 344, 512)
C = (OCHRE, RED, BLUE, GREEN)
NAMES = ("Type I", "Type II", "Type III", "Type IV")
SUB = ("IgE on a mast cell", "IgG or IgM on a cell", "immune complexes", "T cells")
for x, c, n, s in zip(X, C, NAMES, SUB):
    box(x, 8, 160, 218, c, 0.05)
    text(x + 80, 27, n, c, "middle", True, 14)
    text(x + 80, 43, s, INK, "middle")
# I: mast cell with IgE, allergen bridging two IgE
cell(88, 140, 34, OCHRE)
for a, b in ((74, 118), (88, 132), (102, 146), (78, 160), (96, 162)):
    o.append(f'<circle cx="{a}" cy="{b}" r="4" fill="{OCHRE}"/>')
ab(76, 107)
ab(100, 107)
o.append(f'<rect x="80" y="76" width="16" height="12" fill="{INK}"/>')
text(103, 82, "allergen")
path("M122 150H150", INK, 1.6, "", "none", True)
text(88, 192, "granules empty:", INK, "middle")
text(88, 206, "histamine and others", INK, "middle")
# II: target cell with antibodies on it
cell(256, 140, 30, RED)
for a in (238, 256, 274):
    o.append(f'<rect x="{a - 4}" y="{106 if a == 256 else 112}" width="8" height="7" fill="{INK}"/>')
    ab(a, 86 if a == 256 else 92, BLUE, False)
text(256, 78, "stems call helpers", INK, "middle")
text(256, 192, "cell coated: destroyed,", INK, "middle")
text(256, 206, "or its function changed", INK, "middle")
# III: vessel wall with clumps
path("M356 160H492", BLUE, 6)
for x0, y0 in ((388, 132), (430, 136), (466, 130)):
    ab(x0, y0 + 14, BLUE, True)
    for dx in (-8, 8):
        o.append(f'<rect x="{x0 + dx - 4}" y="{y0 - 11}" width="8" height="7" fill="{INK}"/>')
text(424, 84, "soluble antigen", INK, "middle")
text(424, 98, "+ antibody", INK, "middle")
text(424, 178, "vessel wall", BLUE, "middle")
text(424, 194, "clumps lodge: complement,", INK, "middle")
text(424, 208, "neutrophils", INK, "middle")
# IV: T cell and macrophage
cell(556, 128, 18, GREEN)
text(556, 132, "T", INK, "middle", True, 13)
cell(632, 128, 28, RED)
text(632, 125, "macro-", INK, "middle")
text(632, 139, "phage", INK, "middle")
path("M576 128H601", INK, 1.6, "", "none", True)
text(592, 74, "cytokines, such as", INK, "middle")
text(592, 88, "interferon gamma", INK, "middle")
text(592, 192, "cells gather, activate", INK, "middle")
text(592, 206, "and damage tissue", INK, "middle")
# time axis, log scale, hours
L, R = 130, 660
def tx(h):
    lo, hi = log10(1 / 60), log10(24 * 30)
    return round(L + (R - L) * (log10(h) - lo) / (hi - lo))
text(8, 254, "Typical onset after exposure (logarithmic scale)", INK, "start", True, 12)
for i, (n, a, b, s, c) in enumerate((("Type I", 1 / 60, 1, "minutes, at times a few hours", OCHRE), ("Type II", 2, 24, "2 to 24 h (varies)", RED),
                                     ("Type III", 168, 504, "1 to 3 weeks (drugs)", BLUE), ("Type IV", 48, 168, "2 to 7 days (drugs)", GREEN))):
    y = 270 + 28 * i
    text(8, y + 13, n, c, "start", True, 12)
    o.append(f'<rect x="{tx(a)}" y="{y}" width="{tx(b) - tx(a)}" height="17" fill="{c}" fill-opacity="0.45" stroke="{c}"/>')
    if i < 2:
        text(tx(b) + 8, y + 13, s)
    else:
        text(tx(a) - 8, y + 13, s, INK, "end")
path(f"M{L} 388H{R}")
for h, s in ((1 / 60, "1 min"), (1 / 6, "10 min"), (1, "1 h"), (10, "10 h"), (24, "1 d"), (72, "3 d"), (168, "7 d"), (720, "30 d")):
    path(f"M{tx(h)} 388v6")
    text(tx(h), 408, s, INK, "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
