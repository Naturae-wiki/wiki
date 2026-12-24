"""A nephron with a long loop, its collecting duct and its blood vessels, with numbered segments.

Schematic, not to scale: the tubule is unfolded into one plane and widened.

Used by content/anatomy/urogenital-system/nephron-structure.md.

Writes a small hand-built SVG next to this script.
Run: python figures/anatomy/urogenital-system/nephron-segments-and-vessels.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 500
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

o.append(f'<rect x="20" y="40" width="430" height="190" fill="#f6ead9"/>')
o.append(f'<rect x="20" y="230" width="430" height="240" fill="#f0dcd2"/>')
path("M20 230H450", INK, 1, "none", ' stroke-dasharray="6 4"')
text(28, 58, "CORTEX")
text(28, 460, "MEDULLA")


def tube(d, w, c, light):
    """A tubule: outer line in the wall colour, inner line in the colour of the lumen."""
    path(d, c, w, "none", ' stroke-linecap="round"')
    path(d, light, w - 5, "none", ' stroke-linecap="round"')


# vessels
path("M46 230V74", RED, 6)
path("M46 82H200C220 82 222 100 222 114", RED, 5)
path("M222 146C222 176 206 190 200 214", RED, 3)
path("M200 214V404C200 422 224 422 224 404V214", RED, 2)
path("M224 404V214", BLUE, 2.5)
arrow(200, 290, 200, 304, RED, 2, 9)
arrow(224, 306, 224, 290, BLUE, 2, 9)
# collecting duct first, then the nephron in the order of flow
tube("M420 70V470", 20, OCHRE, "#fbf3df")
tube("M143 130C100 124 96 160 122 164C146 168 146 192 116 188C74 184 78 210 104 214C112 216 116 222 116 230V290", 15, GREEN, "#eef4e4")
tube("M116 296V420C116 456 274 456 274 420V346", 8, INK, "white")
tube("M274 340V200C274 170 236 164 236 130C236 100 274 94 290 110", 13, BLUE, "#e6eef5")
tube("M296 114C318 130 316 78 338 84C360 90 340 140 362 142C382 144 372 104 386 98L408 98", 13, RED, "#fbeeea")
# renal corpuscle: capsule, space, tuft
circle(185, 130, 42, "white", GREEN, 3)
path("M222 114C206 92 168 90 160 112C150 124 156 134 166 134C152 142 164 166 182 160C196 170 214 160 222 146"
     "M222 114C204 102 186 112 192 124C198 131 186 142 195 148C206 155 214 150 222 146", RED, 4)
path("M147 130h-9", "#eef4e4", 10)
arrow(116, 252, 116, 276, INK, 1.5, 7)
arrow(274, 262, 274, 238, INK, 1.5, 7)
arrow(420, 390, 420, 430, INK, 1.5, 8)


def tag(x, y, n):
    circle(x, y, 9, "white", INK, 1.2)
    text(x, y + 4, n, "middle", INK, ' font-weight="bold" font-size="11"')


for n, x, y in ((1, 178, 185), (2, 82, 172), (3, 94, 340), (4, 300, 262), (5, 254, 132), (6, 340, 160), (7, 396, 250),
                (8, 124, 68), (9, 228, 192), (10, 244, 380)):
    tag(x, y, n)
LEG = (("1", "renal corpuscle: tuft of capillaries", "in Bowman's capsule"),
       ("2", "proximal tubule: cuboidal cells", "with brush border"),
       ("3", "thin limbs of the loop: flat cells", ""),
       ("4", "thick ascending limb: cuboidal", ""),
       ("5", "macula densa, touching the", "vascular pole of its corpuscle"),
       ("6", "distal convoluted tubule and", "connecting tubule"),
       ("7", "collecting duct, shared by", "several nephrons"),
       ("8", "afferent arteriole", ""),
       ("9", "efferent arteriole", ""),
       ("10", "vasa recta: down (red),", "up (blue)"))
y = 56
for n, a, b in LEG:
    tag(468, y - 4, n)
    text(482, y, a, "start", INK, ' font-size="11"')
    if b:
        text(482, y + 15, b, "start", INK, ' font-size="11"')
    y += 43 if b else 30
text(235, 490, "arrows: direction of flow; not to scale", "middle")
text(420, 490, "to the papilla", "middle", INK, ' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
