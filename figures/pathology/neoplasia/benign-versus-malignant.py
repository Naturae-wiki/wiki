"""Benign and malignant growth compared: the edge of the tumour above, single cells below.

The nuclei in the lower row are drawn to scale from the nucleus-to-cytoplasm ratio by volume:
nucleus diameter / cell diameter = (r / (1 + r)) ** (1/3).
Used by content/pathology/neoplasia/benign-and-malignant-tumours.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/neoplasia/benign-versus-malignant.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 680, 420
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


PALE, PINK = "#e9efe2", "#ecdcd8"


def vessel(x):
    path(f"M{x} 60V250", RED, 1.6)
    path(f"M{x + 26} 60V250", RED, 1.6)


title(170, 22, "Benign")
title(510, 22, "Malignant")
for x in (20, 360):
    o.append(f'<rect x="{x}" y="34" width="300" height="230" fill="none" stroke="{INK}" stroke-width="0.8"/>')
# benign: smooth outline with a capsule
o.append(f'<ellipse cx="150" cy="150" rx="86" ry="74" fill="{PALE}" stroke="{GREEN}" stroke-width="5"/>')
for x, y in ((100, 118), (128, 100), (160, 98), (192, 112), (90, 150), (120, 138), (150, 132), (182, 144), (212, 142), (104, 180), (134, 170), (166, 168), (198, 176), (150, 200), (178, 202), (122, 204)):
    circle(x, y, 11, "white", GREEN, 1.2)
    circle(x, y, 4, GREEN, GREEN, 1)
path("M264 60C262 110 280 190 264 250", RED, 1.6)
path("M290 60C288 110 304 190 290 250", RED, 1.6)
text(150, 54, "smooth edge, capsule", "middle", GREEN)
text(150, 252, "pushes tissue aside", "middle")
# malignant: tongues, vessel entry
path("M400 110C424 76 470 100 486 78C500 66 520 80 512 100C540 104 560 116 586 118C606 118 606 134 588 134C566 134 556 142 548 152"
     "C566 176 588 188 586 206C578 214 556 192 536 188C520 200 506 226 488 238C476 240 482 214 474 200"
     "C446 212 420 214 404 196C390 192 376 208 370 200C374 180 388 172 386 156C388 136 388 122 400 110Z", RED, 1.8, PINK)
vessel(596)
for x, y, r, n in ((420, 124, 10, 6), (446, 116, 13, 9), (478, 106, 9, 6), (500, 122, 15, 11), (412, 150, 12, 9), (444, 150, 9, 5), (474, 146, 14, 10), (508, 160, 10, 7), (530, 134, 9, 7), (424, 180, 13, 10), (460, 180, 10, 8), (494, 188, 14, 11), (536, 164, 11, 9), (490, 216, 8, 6), (566, 126, 7, 5), (560, 186, 8, 6)):
    circle(x, y, r, "white", RED, 1.2)
    circle(x, y, n, RED, RED, 1)
for x, y in ((609, 126), (609, 168), (609, 208)):
    circle(x, y, 8, "white", RED, 1.2)
    circle(x, y, 6, RED, RED, 1)
arrow(609, 218, 609, 246, RED, 1.5, 7)
text(470, 54, "irregular tongues, no true capsule", "middle", RED)
text(462, 256, "enters tissue and vessels", "middle")
# cells to scale
path("M20 280H660", INK, 0.6, "none", ' stroke-dasharray="3 3"')
R = 40


def cell(x, r, c, fill, label):
    d = (r / (1 + r)) ** (1 / 3)
    circle(x, 350, R, fill, c, 2)
    circle(x, 350, round(R * d), c, c, 1, ' fill-opacity="0.55"')
    title(x, 300, label, "middle", c)
    text(x, 408, f"nucleus {100 * d:.0f} % of diameter", "middle")


cell(150, 1 / 5, GREEN, PALE, "nucleus : cytoplasm 1 : 5")
cell(420, 1, RED, PINK, "nucleus : cytoplasm 1 : 1")
# abnormal mitosis with three poles
circle(590, 350, R, PINK, RED, 2)
for k in range(3):
    a = -1.57 + k * 2.094
    path(f"M590 350L{round(590 + 32 * cos(a))} {round(350 + 32 * sin(a))}", INK, 1)
    b = a + 1.047
    x, y = round(590 + 10 * cos(b)), round(350 + 10 * sin(b))
    path(f"M590 350L{round(590 + 24 * cos(b))} {round(350 + 24 * sin(b))}", RED, 6)
title(590, 300, "abnormal mitosis", "middle", RED)
text(590, 408, "three poles", "middle")
text(285, 354, "anaplasia", "middle")
arrow(210, 362, 360, 362)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
