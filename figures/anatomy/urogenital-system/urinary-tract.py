"""Ureters and bladder from the front, the oblique passage through the bladder wall, and bladder size.

Left: schematic front view (the person's right is on the left); numbers 1 to 3 mark the usual narrow
places. Top right: ureter in the bladder wall, empty and full. Bottom right: bladder drawn as a sphere
at 100 and 400 mL, radii computed and drawn to a common scale.
Used by content/anatomy/urogenital-system/urinary-tract-anatomy.md.
Run: python figures/anatomy/urogenital-system/urinary-tract.py
"""
from math import pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 470
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" '
       f'stroke-linecap="round" stroke-linejoin="round">',
       f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
       f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, anchor="start", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(d, col=INK, w=1.2, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"{extra}/>')


def shape(d, fill, op=.25, w=1.4, stroke=INK):
    out.append(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}"/>')


def lab(x, y, s, px, py, anchor="start"):
    text(x, y, s, anchor)
    line(f"M{x - 4 if anchor == 'start' else x + 4} {y - 4}L{px} {py}", INK, .8)


B = ' font-weight="bold"'
text(10, 16, "From kidney to outside (front view)", extra=B)
# psoas muscles
shape("M176 60L150 190L118 300L132 304L172 220L190 70Z", OCHRE, .16, .8, OCHRE)
shape("M224 60L250 190L282 300L268 304L228 220L210 70Z", OCHRE, .16, .8, OCHRE)
# aorta and iliac arteries
line("M200 44V196L162 236M200 196L238 236", RED, 10)
line("M162 236L128 290M238 236L272 290M162 236L166 292M238 236L234 292", RED, 6)
# kidneys
shape("M112 62C84 66 76 94 80 120C84 146 104 156 116 144C124 134 114 122 114 112C114 100 130 88 128 76C126 66 120 62 112 62Z", RED, .35)
shape("M288 52C316 56 324 84 320 110C316 136 296 146 284 134C276 124 286 112 286 102C286 90 270 78 272 66C274 56 280 52 288 52Z", RED, .35)
# renal pelves and ureters: down on the psoas, over the iliac vessels, along the pelvic wall, then medially
shape("M112 96Q132 98 144 124L138 128Q130 118 112 118Z", GREEN, .7, .8)
shape("M288 86Q268 88 256 114L262 118Q270 108 288 108Z", GREEN, .7, .8)
line("M141 126Q154 180 156 232Q146 252 138 288Q136 326 176 347", GREEN, 5)
line("M259 116Q246 180 244 232Q254 252 262 288Q264 326 224 347", GREEN, 5)
# bladder, opened, with trigone and urethra
shape("M200 306C238 306 254 326 250 348C246 374 216 388 208 398V436H192V398C184 388 154 374 150 348C146 326 162 306 200 306Z", BLUE, .15, 5)
shape("M178 350L222 350L200 392Z", OCHRE, .5, 1)
for x in (178, 222):
    out.append(f'<ellipse cx="{x}" cy="350" rx="4" ry="2.4" fill="white" stroke="{INK}"/>')
line("M200 394V440", INK, 3)
for n, x, y in ((1, 120, 142), (2, 124, 226), (3, 142, 366)):
    out.append(f'<circle cx="{x}" cy="{y}" r="9" fill="white" stroke="{INK}"/>')
    text(x, y + 4, str(n), "middle", B)
line("M128 138L138 132M133 228L151 232M150 361L168 346", INK, .8)
lab(334, 70, "kidney", 316, 82)
lab(334, 100, "renal pelvis", 270, 100)
lab(334, 172, "ureter, on psoas", 250, 178)
lab(334, 226, "iliac arteries", 258, 266)
lab(300, 330, "bladder", 252, 340)
lab(300, 366, "trigone", 208, 366)
lab(300, 404, "bladder neck", 206, 398)
lab(300, 430, "urethra", 204, 424)
for x, t in ((10, "1 outlet of the renal pelvis"), (194, "2 pelvic brim"), (300, "3 bladder wall")):
    text(x, 458, t)

# ---- oblique passage through the bladder wall
text(448, 16, "The bladder wall as a valve", extra=B)
for x0, name, gap in ((448, "nearly empty", 1), (592, "full", 0)):
    top, low = (60, 100) if gap else (66, 92)
    shape(f"M{x0} {top}H{x0 + 118}V{low}H{x0}Z", BLUE, .18)
    if gap:
        line(f"M{x0 + 18} 122L{x0 + 34} {low}L{x0 + 90} {top}", GREEN, 8)
        line(f"M{x0 + 90} {top - 2}Q{x0 + 98} {top - 12} {x0 + 110} {top - 14}", INK, 1.2, ' marker-end="url(#a)"')
    else:
        line(f"M{x0 + 18} 122L{x0 + 30} {low + 4}", GREEN, 8)
        line(f"M{x0 + 34} {low - 2}L{x0 + 90} {top}", GREEN, 2.6)
        for k in (20, 44, 68, 104):
            line(f"M{x0 + k} 38V{top - 4}", INK, 1.4, ' marker-end="url(#a)"')
    text(x0 + 59, 34, name, "middle")
    text(x0 + 32, 126, "ureter")
text(448, 150, "Pressure inside a filling bladder squeezes the")
text(448, 165, "slanting ureter shut, so urine does not run back.")

# ---- bladder as a sphere
text(448, 206, "Filling: volume grows faster than radius", extra=B)
SC = 15                                                          # pixels per cm
r = {v: (3 * v / (4 * pi)) ** (1 / 3) for v in (100, 400)}
base = 412
for v, x in ((100, 506), (400, 630)):
    R = r[v] * SC
    y = round(base - R)
    out.append(f'<circle cx="{x}" cy="{y}" r="{R:.0f}" fill="{BLUE}" fill-opacity=".2" stroke="{INK}" '
               f'stroke-width="{4.6 if v == 100 else 2.2}"/>')
    line(f"M{x} {y}H{round(x + R - 3)}", INK, 1.2, ' marker-end="url(#a)"')
    text(x, y - 8, f"{r[v]:.1f} cm", "middle")
    text(x, base + 20, f"{v} mL", "middle", B)
text(448, 454, f"4 × the volume, {r[400] / r[100]:.1f} × the radius, thinner wall")
print(r)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
