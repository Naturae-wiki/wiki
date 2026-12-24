"""Reactive oxygen species: where they come from, what removes them, and the chain reaction in a membrane.

Used by content/pathology/cell-injury/free-radical-cell-injury.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/cell-injury/oxidants-and-defences.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 690, 400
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


def box(x, y, w, h, lines, c=INK, fill="white"):
    """Rounded box with centred lines of text."""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle")


PALE = "#f3ead9"
title(12, 18, "From oxygen to a radical that cannot be stopped", "start")
box(12, 44, 70, 40, ["oxygen", "O₂"])
box(190, 44, 100, 40, ["superoxide", "O₂•⁻"], OCHRE)
box(360, 44, 130, 40, ["hydrogen peroxide", "H₂O₂"], OCHRE)
box(570, 44, 108, 40, ["water", "H₂O"], BLUE)
arrow(82, 64, 188, 64)
text(135, 38, "+ 1 electron", "middle")
text(12, 106, "leak from mitochondria,")
text(12, 121, "NADPH oxidase of phagocytes")
arrow(290, 64, 358, 64, BLUE)
text(324, 38, "SOD", "middle", BLUE)
arrow(490, 64, 568, 64, BLUE)
text(530, 27, "catalase,", "middle", BLUE)
text(530, 40, "GPx + GSH", "middle", BLUE)
arrow(425, 84, 425, 142, RED)
text(433, 108, "free iron, Fe²⁺", "start", RED)
text(433, 123, "(Fenton reaction)", "start", RED)
box(350, 142, 150, 40, ["hydroxyl radical", "•OH"], RED, "#ecdcd8")
arrow(200, 162, 348, 162, RED)
text(12, 159, "ionising radiation splits water", "start", RED)
arrow(500, 162, 566, 162, RED)
text(572, 151, "proteins, DNA,", "start")
text(572, 166, "lipids: damage", "start")
text(572, 181, "where it forms", "start")
path("M12 200H678", INK, 0.8, "none", ' stroke-dasharray="3 3"')
title(12, 222, "In a membrane one hit becomes a chain", "start")
path("M425 182V238H112V248", RED, 1.8)
arrow(112, 240, 112, 254, RED)
box(40, 254, 144, 40, ["lipid radical", "R•"], RED)
box(290, 254, 144, 40, ["peroxyl radical", "ROO•"], RED)
arrow(184, 274, 288, 274, RED)
text(236, 266, "+ O₂, fast", "middle")
path("M362 294V340H112", RED, 1.8)
arrow(112, 340, 112, 296, RED)
text(237, 333, "takes H from the next lipid", "middle")
text(237, 357, "leaving a hydroperoxide, ROOH", "middle")
arrow(434, 274, 518, 274, BLUE)
text(476, 266, "vitamin E", "middle", BLUE)
box(520, 254, 156, 40, ["radical trapped:", "chain ends"], BLUE)
arrow(344, 353, 394, 353, BLUE)
text(400, 350, "GPX4 + GSH turn ROOH into a", "start", BLUE)
text(400, 365, "harmless alcohol", "start", BLUE)
text(12, 388, "Red: damage. Blue: defence. SOD, superoxide dismutase; GPx, glutathione peroxidase; GSH, glutathione.")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
