"""Schematic section of a lymph node: compartments, and the routes of lymph and lymphocytes.

Not to scale; positions of follicles and vessels are chosen for legibility.

Used by content/immunology/antigen-presentation/lymphoid-organs.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/antigen-presentation/lymph-node-structure.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 420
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

# node outline (bean, hilum on the right) and the inner edge of the subcapsular sinus
path("M400 160C410 90 340 60 250 62C130 64 60 130 60 215C60 300 130 366 250 368C340 370 410 340 400 270"
     "C370 255 370 175 400 160Z", INK, 3, "#f3ead9")
path("M382 162C388 105 330 78 250 79C142 81 77 138 77 215C77 292 142 349 250 351C330 352 388 325 382 268"
     "C352 250 352 180 382 162Z", INK, 1, "white")
# paracortex
path("M290 125C210 105 135 145 135 215C135 285 210 325 290 305C262 280 262 150 290 125Z", OCHRE, 1.5, "#f6e7c8")
# follicles with germinal centres in two of them
for x, y, g in ((258, 101, 1), (190, 113, 0), (133, 147, 1), (106, 200, 0), (113, 256, 1), (158, 304, 0), (228, 328, 1)):
    circle(x, y, 19, "#c9d8e4", BLUE)
    if g:
        circle(x, y, 9, "white", BLUE, 1.2, ' stroke-dasharray="3 2"')
# medullary cords, sinuses between them
for y in (165, 190, 240, 265):
    path(f"M290 {y}H350", GREEN, 9, "none", ' stroke-linecap="round" stroke-opacity="0.55"')
# afferent lymphatics
arrow(120, 40, 143, 84, BLUE, 3, 11)
arrow(28, 150, 66, 167, BLUE, 3, 11)
arrow(28, 290, 70, 275, BLUE, 3, 11)
# efferent lymphatic
arrow(340, 215, 470, 215, BLUE, 3, 11)
# artery, high endothelial venule and vein
arrow(470, 180, 402, 180, RED, 3, 11)
path("M402 180C340 186 300 160 240 170L200 185", RED, 2)
path("M200 185C176 200 176 232 200 245", INK, 7)
path("M200 185C176 200 176 232 200 245", "white", 3)
path("M200 245C250 262 330 246 402 250", INK, 2)
arrow(402, 250, 470, 250, INK, 3, 11)
# T cell leaving the venule
arrow(188, 214, 225, 214, OCHRE, 2, 8)
circle(234, 214, 6, "#B07A2A")
# labels
text(20, 28, "afferent lymphatics: lymph, antigen, dendritic cells", "start", BLUE)
text(478, 184, "artery: blood", "start", RED)
text(478, 219, "efferent lymphatic: lymph", "start", BLUE)
text(478, 234, "and recirculating lymphocytes", "start", BLUE)
text(478, 262, "vein: blood")
for x, y, X, Y, s in ((262, 92, 420, 60, "follicle (B cells), here with"), (255, 150, 420, 104, "paracortex (T cells)"),
                      (340, 266, 420, 312, "medulla: cords of tissue"), (182, 236, 420, 352, "high endothelial venule:"),
                      (300, 360, 420, 392, "subcapsular sinus, under the capsule")):
    path(f"M{x} {y}L{X - 6} {Y - 4}", INK, 0.8)
    text(X, Y, s)
text(420, 75, "a germinal centre (dashed circle)")
text(420, 327, "with lymph sinuses between")
text(420, 367, "lymphocytes leave the blood here")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
