"""Internal female reproductive organs: front view, and position between bladder and rectum from the side.

Schematic, not to scale. In the front view one half of the uterus, one tube and one ovary are shown cut.
Used by content/anatomy/urogenital-system/female-reproductive-anatomy.md.
Run: python figures/anatomy/urogenital-system/female-internal-organs.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 400
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" '
       f'stroke-linecap="round" stroke-linejoin="round">']


def text(x, y, s, anchor="start", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(d, col=INK, w=1.2, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"{extra}/>')


def shape(d, fill, op=1.0, w=1.4, extra=""):
    out.append(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{INK}" stroke-width="{w}"{extra}/>')


def lab(x, y, s, px, py, anchor="start"):
    text(x, y, s, anchor)
    line(f"M{x - 4 if anchor == 'start' else x + 4} {y - 4}L{px} {py}", INK, .8)


B = ' font-weight="bold"'
PINK = "#e3bdb2"
text(10, 16, "Front view, partly cut open", extra=B)
# broad ligament behind everything
shape("M62 128Q120 96 220 118Q320 96 378 128Q372 220 262 262H178Q68 220 62 128Z", OCHRE, .14, .8, ' stroke-dasharray="4 3"')
# uterine tubes: wall and lumen
for s in (-1, 1):
    X = lambda x: 220 + s * x
    line(f"M{X(36)} 116Q{X(70)} 104 {X(100)} 104Q{X(134)} 98 {X(148)} 128", INK, 13)
    line(f"M{X(36)} 116Q{X(70)} 104 {X(100)} 104Q{X(134)} 98 {X(148)} 128", PINK, 10.4)
    for a, b in ((130, 150), (138, 156), (147, 158), (156, 155), (164, 148)):
        line(f"M{X(148)} 130L{X(a)} {b}", INK, 5)
        line(f"M{X(148)} 130L{X(a)} {b}", PINK, 3)
    line(f"M{X(34)} 128L{X(88)} 160", INK, 4)
    out.append(f'<ellipse cx="{X(108)}" cy="166" rx="23" ry="13" fill="#f3ead6" stroke="{INK}" stroke-width="1.4"/>')
line("M256 116Q290 104 320 104Q350 100 364 122", INK, 2)
for x, y, r in ((316, 162, 3), (324, 172, 4), (338, 163, 5.5)):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="{INK}"/>')
# uterus: body, cervix, vagina
shape("M220 82C258 82 270 104 262 126C254 158 244 190 240 214Q246 236 240 248H200Q194 236 200 214C196 190 186 158 178 126"
      "C170 104 182 82 220 82Z", PINK, 1, 1.8)
shape("M186 232Q190 262 192 330H248Q250 262 254 232Q250 250 240 250H200Q190 250 186 232Z", RED, .22, 1.6)
line("M186 228Q184 238 187 246M254 228Q256 238 253 246", INK, 1.6)
# cavity with endometrium on the cut half
shape("M190 116Q220 108 250 116Q236 150 224 204Q226 226 223 250H217Q214 226 216 204Q204 150 190 116Z", RED, .75, 1)
shape("M198 120Q220 114 242 120Q230 150 220 198Q210 150 198 120Z", "#ffffff", 1, .8)
line("M220 200V250", "#ffffff", 1.6)
lab(182, 48, "fundus", 212, 90, "end")
lab(270, 48, "body, thick muscular wall", 246, 104)
lab(268, 70, "endometrium", 243, 124)
lab(390, 96, "ampulla of the tube", 340, 102)
lab(390, 160, "fimbriae", 384, 153)
lab(390, 186, "ovary with follicles", 349, 170)
lab(278, 216, "isthmus", 240, 206)
lab(278, 282, "cervix", 236, 242)
lab(278, 316, "vagina", 246, 310)
lab(84, 240, "ligament of", 152, 150, "end")
text(84, 254, "the ovary", "end")
lab(98, 286, "broad ligament", 134, 234, "end")
text(10, 356, "White: uterine cavity and cervical canal. The far end of each tube")
text(10, 371, "opens into the peritoneal cavity; it is not sealed to the ovary.")

# ---- side view, front of the body on the left
text(520, 16, "Side view (front is left)", extra=B)
shape("M526 254Q520 214 556 210Q600 208 606 234Q600 262 574 278Q544 284 526 254Z", BLUE, .25)       # bladder
line("M572 280L562 332", BLUE, 4)
line("M660 130Q704 176 692 226Q684 270 668 330", INK, 21)                                          # rectum
line("M660 130Q704 176 692 226Q684 270 668 330", "#dcc9a4", 18)
shape("M632 242L606 330H624L650 246Q646 236 632 242Z", RED, .25)                                    # vagina
shape("M524 178C520 156 546 146 574 154C606 164 632 196 648 228Q650 244 634 250Q622 244 612 226C596 206 580 200 556 200"
      "C538 200 526 192 524 178Z", PINK, 1, 1.8)                                                    # uterus
line("M544 176Q590 176 638 242", RED, 2.4)
line("M512 200Q530 214 556 208Q588 206 604 222Q596 200 556 200Q520 200 522 176Q524 144 574 152Q632 170 658 246Q666 252 676 226Q680 200 652 142",
     GREEN, 1.6, ' stroke-dasharray="5 3"')
text(560, 244, "bladder", "middle")
text(520, 134, "uterus")
line("M544 138L556 152", INK, .8)
text(668, 118, "rectum", "middle")
text(536, 350, "urethra", "middle")
line("M544 338L561 322", INK, .8)
text(612, 350, "vagina", "middle")
text(520, 376, "Dashed: peritoneum. It dips in front", extra=f' fill="{GREEN}"')
text(520, 391, "of and behind the uterus.", extra=f' fill="{GREEN}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
