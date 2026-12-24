"""Acute inflammation: a small vessel at rest and the same vessel during acute inflammation.

Schematic, not to scale. Used by content/pathology/inflammation-and-repair/acute-inflammation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/inflamed-vessel.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 680, 470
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


def circle(x, y, r, fill="white", c=INK, w=1.5, extra=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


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


def neutrophil(x, y, r=11):
    circle(x, y, r, "white", BLUE, 2)
    for dx, dy in ((-4, -2), (3, -4), (3, 4)):
        circle(x + dx, y + dy, 3, BLUE, BLUE, 1)


def wall(y, xs, w):
    """Row of flat endothelial cells starting at the given x positions."""
    for x in xs:
        o.append(f'<rect x="{x}" y="{y - 5}" width="{w}" height="10" rx="5" fill="{PALE}" stroke="{INK}"/>')


def red_cells(pts):
    for x, y in pts:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="10" ry="6" fill="#d9a79c" stroke="{RED}"/>')


# resting vessel
title(20, 22, "At rest", "start")
wall(45, range(20, 640, 62), 60)
wall(95, range(20, 640, 62), 60)
red_cells([(60, 70), (100, 66), (145, 74), (190, 68), (235, 72), (330, 68), (375, 74), (420, 67), (465, 72), (550, 69), (595, 72)])
neutrophil(283, 70)
neutrophil(508, 70)
text(340, 122, "narrow vessel, cells side by side, proteins kept in the blood", "middle")
# inflamed vessel
path("M20 134H660", INK, 0.6, "none", ' stroke-dasharray="3 3"')
title(20, 156, "Acute inflammation", "start")
text(660, 156, "wider vessel: heat and redness", "end")
wall(175, range(20, 640, 62), 60)
wall(290, (20, 100, 180, 260, 354, 434, 514, 594), 66)
red_cells([(50, 215), (90, 226), (128, 212), (170, 224), (212, 213), (256, 226), (300, 214), (345, 225), (390, 213), (436, 226), (480, 214), (526, 225), (570, 213), (615, 224)])
neutrophil(60, 250)
neutrophil(148, 272)
neutrophil(214, 272)
# neutrophil squeezing through a gap
path("M330 268C346 272 346 284 344 290C346 300 352 312 340 314C326 316 326 302 334 292C330 284 316 276 330 268Z", BLUE, 2, "white")
for y in (276, 305):
    circle(337, y, 3, BLUE, BLUE, 1)
neutrophil(400, 338)
neutrophil(500, 362, 13)
for i, (x, y) in enumerate(((84, 254), (172, 276), (238, 276), (359, 312), (425, 342)), 1):
    text(x, y, str(i), "middle", BLUE, ' font-weight="bold" font-size="14"')
arrow(418, 350, 480, 360, BLUE, 1.5, 7)
# bacteria
for x, y in ((540, 350), (556, 372), (578, 352), (600, 374), (532, 384), (584, 330)):
    o.append(f'<rect x="{x}" y="{y}" width="16" height="7" rx="3" fill="{GREEN}" stroke="{INK}"/>')
text(576, 404, "bacteria", "middle", GREEN)
# plasma proteins leaking
for x, y in ((92, 312), (98, 330), (84, 344), (174, 312), (166, 330), (180, 346), (254, 314), (262, 332), (428, 314), (508, 312), (110, 352), (246, 350), (300, 340)):
    path(f"M{x} {y - 4}l4 4l-4 4l-4 -4z", OCHRE, 1, OCHRE)
text(120, 372, "fluid and proteins leak out", "middle", OCHRE)
text(120, 387, "through the gaps: swelling", "middle", OCHRE)
# macrophage
path("M250 384C262 366 300 366 312 380C330 392 318 416 290 414C262 420 238 404 250 384Z", RED, 2, PALE)
circle(278, 394, 8, "#e0bdb4", RED)
arrow(288, 366, 294, 306, RED, 1.5, 7, ' stroke-dasharray="4 3"')
text(326, 396, "resident macrophage", "start", RED)
text(326, 411, "sends signals to the wall", "start", RED)
# legend
for i, s in enumerate(("1 margination", "2 rolling", "3 firm adhesion", "4 crossing", "5 chemotaxis")):
    text((20, 145, 240, 375, 480)[i], 440, s, "start", BLUE)
text(20, 460, "blue: neutrophils; ochre diamonds: plasma proteins; red: red blood cells", "start", INK, ' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
