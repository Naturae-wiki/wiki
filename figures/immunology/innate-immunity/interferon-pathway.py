"""Schematic: an infected cell makes interferon beta; a neighbour with the receptor prepares its defences."""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID = 'text-anchor="middle"'
BOLD = ' font-weight="bold"'


def start(w, h):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    for k, c in (("i", INK), ("r", RED), ("b", BLUE)):
        s.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
    return s


def text(x, y, s, a="", c=INK):
    o.append(f'<text x="{x}" y="{y}" fill="{c}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, f="none", a=""):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def circle(x, y, r, c=INK, f="none", a=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="1.5" {a}/>')


def rect(x, y, w, h, c=INK, f="none", a=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{c}" {a}/>')


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


def box(x, y, w, h, lines, c=INK, f="#fff"):
    rect(x, y, w, h, c, f, 'rx="6"')
    y0 = y + h // 2 + 4 - 8 * (len(lines) - 1)
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 16 * i, s, MID + (BOLD if i == 0 else ""))


def arrow(d, c="i"):
    path(d, {"i": INK, "r": RED, "b": BLUE}[c], 1.8, "none", f'marker-end="url(#{c})"')


o = start(680, 420)
rect(6, 34, 222, 376, RED, "#f8efec", 'rx="16" stroke-width="2.5"')
rect(330, 34, 344, 376, BLUE, "#e9eff2", 'rx="16" stroke-width="2.5"')
text(117, 22, "Infected cell: gives the alarm", MID + BOLD, RED)
text(502, 22, "Neighbour: prepares", MID + BOLD, BLUE)
box(26, 50, 182, 44, ["Viral RNA or DNA", "inside the cell"], RED)
arrow("M117 96V116")
box(26, 120, 182, 60, ["Sensors", "RIG-I, MDA5, cGAS,", "Toll-like receptors"])
arrow("M117 182V202")
box(26, 206, 182, 44, ["IRF3, IRF7, NF-κB", "enter the nucleus"])
arrow("M117 252V272")
box(26, 276, 182, 44, ["Interferon genes", "switched on"])
path("M208 298H264V96", RED, 1.8)
arrow("M264 96H342", "r")
text(279, 74, "IFN-β", MID + BOLD, RED)
text(279, 88, "released", MID, RED)
box(346, 74, 116, 44, ["IFNAR", "receptor"], BLUE)
arrow("M464 96H484")
box(488, 74, 172, 44, ["JAK1 and TYK2", "activate the STATs"])
arrow("M574 120V140")
box(488, 144, 172, 44, ["STAT1 + STAT2 + IRF9", "enter the nucleus"])
arrow("M574 190V210")
box(346, 214, 314, 40, ["Hundreds of genes switched on, such as"])
for i, (a, b, c) in enumerate((("PKR", "stops protein synthesis", "*"),
                               ("OAS, RNase L", "cut RNA", "*"),
                               ("MX proteins", "trap parts of some viruses", ""),
                               ("IFITM proteins", "hinder entry into the cell", ""))):
    y = 280 + 24 * i
    circle(356, y - 4, 4, GREEN, "#cfdcc3")
    text(370, y, a + c, BOLD)
    text(486, y, b)
text(346, 384, "* waits until viral double-stranded RNA")
text(346, 400, "appears in this cell")
save()
