"""How neutrophils leave the blood molecule by molecule, and how they eat and kill a microbe; where two inherited defects stop them.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/leave-eat-kill.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 382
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


def cell(x, y, r=20, dots=True):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="{BLUE}" stroke-width="2"/>')
    if dots:
        for dx, dy in ((-6, -4), (4, -6), (1, 5)):
            o.append(f'<circle cx="{x + dx}" cy="{y + dy}" r="4" fill="{BLUE}"/>')


def microbe(x, y, tagged=True):
    o.append(f'<rect x="{x - 13}" y="{y - 6}" width="26" height="12" rx="6" fill="{GREEN}" stroke="{INK}"/>')
    if tagged:
        path(f"M{x - 8} {y - 7}v-7m8 7v-7m8 7v-7M{x - 8} {y + 7}v7m8 -7v7m8 -7v7", OCHRE, 2.5)


title(12, 18, "Leaving the vessel", "start")
o.append(f'<rect x="12" y="28" width="656" height="82" fill="#eef3f6"/>')
text(20, 44, "blood")
arrow(62, 40, 108, 40)
for i in range(7):
    if i != 6:
        o.append(f'<rect x="{12 + 82 * i}" y="110" width="80" height="12" rx="5" fill="{PALE}" stroke="{INK}"/>')
o.append(f'<rect x="504" y="110" width="42" height="12" rx="5" fill="{PALE}" stroke="{INK}"/>')
o.append(f'<rect x="578" y="110" width="90" height="12" rx="5" fill="{PALE}" stroke="{INK}"/>')
cell(110, 82)
path("M98 104v6m10 -7v7m10 -7v7", OCHRE, 3)
arrow(136, 68, 172, 68, BLUE)
cell(320, 88)
path("M306 103v7m9 -3v3m10 -3v3m9 -7v7", RED, 3)
path("M562 78q22 0 20 18q-10 10 -12 22q14 6 10 20q-4 14 -20 14q-16 0 -18 -14q-2 -14 10 -20q-2 -12 -10 -22q-2 -18 20 -18z", BLUE, 2, "white")
for x, y in ((562, 92), (558, 138), (569, 142)):
    o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{BLUE}"/>')
arrow(586, 146, 626, 146, BLUE)
microbe(648, 146, False)
for x, a, b, c in ((110, "1 Rolling", "selectins on the wall catch", "carbohydrate of PSGL-1"),
                   (320, "2 Arrest", "chemokine switches integrins", "on; LFA-1 grips ICAM-1")):
    text(x, 142, a, "middle", INK, ' font-weight="bold"')
    text(x, 158, b, "middle")
    text(x, 174, c, "middle")
text(562, 174, "3 Crossing, then chemotaxis", "middle", INK, ' font-weight="bold"')
text(320, 192, "LAD-I: CD18 fails, no firm grip", "middle", RED)
path("M12 206H668", INK, 1, "none", ' stroke-dasharray="4 4"')

title(12, 226, "Eating and killing", "start")
path("M30 316q0 -30 25 -34q30 -4 60 0q25 4 25 34", BLUE, 2)
path("M72 281v-9m13 9v-9m13 9v-9", RED, 3)
microbe(85, 253)
path("M190 316q0 -34 22 -52q10 -8 14 4q4 28 24 28t24 -28q4 -12 14 -4q22 18 22 52", BLUE, 2)
microbe(250, 272)
path("M350 316q0 -60 60 -62q60 2 60 62", BLUE, 2)
o.append(f'<circle cx="410" cy="291" r="21" fill="{PALE}" stroke="{INK}" stroke-width="1.5"/>')
microbe(410, 291, False)
for x, y in ((366, 296), (376, 278), (446, 278), (454, 298)):
    o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{OCHRE}"/>')
arrow(152, 296, 180, 296)
arrow(322, 296, 342, 296)
arrow(480, 296, 502, 296)
for x, a, b, c in ((85, "4 Binding", "receptors grip IgG", "and C3b (ochre)"),
                   (250, "5 Engulfment", "actin pushes a cup", "around the microbe"),
                   (410, "6 Phagosome", "granules (ochre)", "empty into it")):
    text(x, 338, a, "middle", INK, ' font-weight="bold"')
    text(x, 354, b, "middle")
    text(x, 370, c, "middle")
box(510, 226, 158, 92, [], INK, PALE)
for y, s, r in ((243, "O₂", "NADPH oxidase"), (264, "O₂•⁻", ""), (285, "H₂O₂", "myeloperoxidase"), (308, "HOCl", "")):
    text(518, y, s)
    if r:
        text(664, y + 11, r, "end", BLUE)
for y in (246, 267, 288):
    arrow(530, y, 530, y + 9, INK, 1.5, 5)
text(588, 338, "7 Killing", "middle", INK, ' font-weight="bold"')
text(588, 354, "oxidants and proteins", "middle")
text(588, 370, "CGD: oxidase fails", "middle", RED)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
