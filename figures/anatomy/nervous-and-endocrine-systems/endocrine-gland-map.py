"""Where the endocrine glands lie, and the two glands that are really two organs in one.

Left: front view of the body with the glands in place. Right: the two lobes of the
pituitary (portal vessels against axons) and a cut through an adrenal gland.
Used by content/anatomy/nervous-and-endocrine-systems/endocrine-gland-anatomy.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 500
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, fill="none", c=INK, w=1.5, e=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


def ell(x, y, rx, ry, fill, c=INK, w=1):
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


B = ' font-weight="bold"'
t(12, 20, "Seen from the front", w=B)
# body outline: head, neck, trunk to the top of the thighs
p("M150 116 V138 Q148 150 112 158 Q80 166 76 200 L70 330 M190 116 V138 Q192 150 228 158 Q260 166 264 200 L270 330", c="#998f86")
p("M98 214 Q106 290 100 330 Q90 380 92 470 M242 214 Q234 290 240 330 Q250 380 248 470 M166 470 L170 424 L174 470", c="#998f86")
ell(170, 74, 40, 50, "#fbf8f4", "#998f86", 1.5)
# glands
ell(170, 62, 9, 6, "#dfe8ee", BLUE)
p("M170 68 V74", c=BLUE, w=2)
ell(170, 79, 6, 5, BLUE)
ell(170, 48, 3, 4, OCHRE)
p("M160 130 Q154 146 162 156 Q169 154 168 147 L172 147 Q171 154 178 156 Q186 146 180 130 Q174 134 173 141 H167 Q166 134 160 130 Z", RED, w=1)
for x, y in ((159, 137), (181, 137), (161, 152), (179, 152)):
    ell(x, y, 2, 2, "#fff")
# kidneys (outline only), adrenals, pancreas
ell(128, 302, 14, 24, "#f3efe9", "#998f86")
ell(212, 296, 14, 24, "#f3efe9", "#998f86")
p("M120 281 L130 264 L139 281 Q130 274 120 281 Z", GREEN, w=1)
p("M196 280 Q198 264 214 266 Q222 268 222 273 Q206 268 196 280 Z", GREEN, w=1)
p("M150 306 Q146 294 158 290 Q180 286 204 274 Q212 276 206 283 Q188 296 166 299 Q164 312 156 312 Q150 312 150 306 Z", OCHRE, w=1)
for x in (138, 202):
    ell(x, 372, 7, 5, "#d9a79e")
for x in (163, 177):
    ell(x, 432, 5, 8, "#9fb8c8")


def lab(x, y, x2, y2, lines, c=INK):
    p(f"M{x2} {y2} L{x-4} {y-4}", c="#7d746c", w=1)
    for i, s in enumerate(lines):
        t(x, y + 14 * i, s, c=c)


lab(282, 42, 174, 48, ["pineal gland"], OCHRE)
lab(282, 66, 180, 62, ["hypothalamus and,", "below it, pituitary"], BLUE)
lab(282, 128, 182, 137, ["thyroid, with four", "parathyroids (white", "dots) on its back"], RED)
lab(282, 254, 223, 270, ["adrenal, on each", "kidney"], GREEN)
lab(282, 302, 192, 291, ["pancreas, with", "islets inside"], OCHRE)
lab(282, 370, 210, 372, ["ovaries (female)"], RED)
lab(282, 436, 183, 432, ["testes (male)"], BLUE)

# pituitary inset
o.append(f'<rect x="420" y="8" width="252" height="250" fill="#fff" stroke="#cfc7bd"/>')
t(430, 26, "Pituitary, side view", w=B)
p("M452 40 H640 Q636 82 580 90 L576 120 H540 L536 90 Q470 84 452 40 Z", "#eef3f6", BLUE)
t(546, 56, "hypothalamus", "middle", BLUE)
ell(512, 164, 42, 44, "#f1dfda", RED, 1.5)
ell(598, 164, 38, 42, "#dfe8ee", BLUE, 1.5)
p("M568 118 Q570 128 578 134 M548 118 Q540 122 532 126", c=BLUE)
# axons to the posterior lobe
for d in ("M600 72 Q572 90 572 116 Q576 132 600 144", "M584 70 Q566 92 566 118 Q570 142 584 154"):
    p(d, c=BLUE, w=1.5)
ell(600, 71, 3, 3, BLUE)
ell(584, 69, 3, 3, BLUE)
ell(601, 145, 3, 3, BLUE)
ell(585, 155, 3, 3, BLUE)
# portal vessels
p("M546 100 Q540 122 516 144 M552 104 Q548 130 524 158", c=RED, w=2.5, e=' stroke-dasharray="6 3"')
ell(520, 71, 3, 3, INK)
p("M522 74 Q534 88 545 98", c=INK, w=1)
t(512, 180, "anterior", "middle", RED)
t(512, 194, "lobe", "middle", RED)
t(599, 178, "posterior", "middle", BLUE)
t(599, 192, "lobe", "middle", BLUE)
t(430, 224, "- - -  portal vessels carry signals", c=RED)
t(430, 246, "——  axons carry the hormone itself", c=BLUE)

# adrenal inset: a wedge from capsule to medulla
o.append(f'<rect x="420" y="268" width="252" height="224" fill="#fff" stroke="#cfc7bd"/>')
t(430, 286, "Adrenal, from surface to core", w=B)
rows = [(294, 10, "#998f86", "capsule", ""), (304, 26, "#dbe5cf", "zona glomerulosa", "aldosterone"),
        (330, 66, "#c3d3ae", "zona fasciculata", "cortisol"),
        (396, 26, "#a9bf8d", "zona reticularis", "androgens"),
        (422, 40, "#e7c9c2", "medulla", "adrenaline")]
for y, h, f, a, b in rows:
    o.append(f'<rect x="430" y="{y}" width="60" height="{h}" fill="{f}" stroke="{INK}" stroke-width="0.8"/>')
    if b:
        t(498, y + h // 2 + 1, a, w=B)
        t(498, y + h // 2 + 14, b)
    else:
        t(498, y + 6, a)
t(430, 481, "cortex: three zones of steroid cells", c=INK)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
