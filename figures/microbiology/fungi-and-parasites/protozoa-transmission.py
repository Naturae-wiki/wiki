"""Four ways in which pathogenic protozoa pass from host to host.

Schematic, not to scale. Used by content/microbiology/fungi-and-parasites/pathogenic-protozoa.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/fungi-and-parasites/protozoa-transmission.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 520
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">',
       f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
       f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{INK}"/></marker></defs>']


def path(d, color=INK, w=1.6, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{extra}/>')


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def box(x, y, w, h, color, name, dash=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{color}" fill-opacity="0.07" '
               f'stroke="{color}" stroke-width="1.6"{dash}/>')
    text(x + w // 2, y + 17, name, extra=f' font-weight="bold" fill="{color}"')


def arrow(d):
    path(d, INK, 1.6, ' marker-end="url(#a)"')


def cyst(x, y, r=13, nuclei=4):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{OCHRE}" stroke-width="4"/>')
    if nuclei:
        path(f"M{x - 4} {y - 4}h0M{x + 4} {y - 4}h0M{x - 4} {y + 4}h0M{x + 4} {y + 4}h0", RED, 4)


def flagellate(x, y, n=3, nuclei=(0,), turn=0):
    out.append(f'<g transform="rotate({turn} {x} {y})">')
    path("".join(f"M{x - 4 + 4 * k} {y + 14}q-4 7 0 12t0 9" for k in range(n)), INK, 1.4)
    out.append(f'<path d="M{x} {y - 16}q13 6 9 20q-3 10 -9 13q-6 -3 -9 -13q-4 -14 9 -20z" fill="#fff" stroke="{BLUE}" stroke-width="2.2"/>')
    path("".join(f"M{x + k} {y - 4}h0" for k in nuclei), RED, 5)
    out.append("</g>")


def slender(x, y):
    path(f"M{x - 16} {y + 4}q8 -12 16 -4t16 -4q6 -4 10 2", BLUE, 3.4)
    path(f"M{x} {y}h0", RED, 6)


def title(x, y, a, b):
    out.append(f'<text x="{x}" y="{y}" font-size="13"><tspan font-weight="bold">{a}</tspan> <tspan font-style="italic">{b}</tspan></text>')


dash = ' stroke-dasharray="5 4"'
path("M360 16V504M16 262H704", INK, 0.6, ' stroke-dasharray="4 4"')

# A faecal-oral
title(18, 26, "A  Swallowed cysts:", "Giardia")
box(18, 44, 130, 180, OCHRE, "water, food, hands", dash)
box(214, 44, 130, 180, BLUE, "human gut")
cyst(83, 118)
text(83, 156, "cyst: thick wall,")
text(83, 171, "does not feed,")
text(83, 186, "survives outside")
flagellate(279, 100, 3, (-4, 4))
text(279, 156, "trophozoite: feeds,")
text(279, 171, "attaches to the wall")
text(279, 186, "and divides in two")
arrow("M150 92H212")
text(181, 84, "swallowed")
arrow("M212 206H150")
text(181, 198, "in faeces")

# B direct
title(376, 26, "B  Direct contact:", "Trichomonas vaginalis")
box(376, 44, 130, 180, BLUE, "human")
box(572, 44, 130, 180, BLUE, "human")
for x in (441, 637):
    flagellate(x, 114, 4, (0,), 180)
    text(x, 160, "trophozoite in the")
    text(x, 175, "genital tract")
arrow("M508 108H570")
text(539, 100, "sexual")
text(539, 124, "contact")

# C vector
title(18, 286, "C  Insect vector:", "Trypanosoma cruzi")
box(18, 304, 130, 190, GREEN, "blood-sucking bug")
box(214, 304, 130, 190, BLUE, "human")
slender(78, 346)
text(83, 370, "divides in the midgut")
arrow("M83 378V408")
slender(78, 426)
text(83, 450, "infective form")
text(83, 465, "in the hindgut")
out.append(f'<rect x="246" y="334" width="66" height="44" rx="8" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
out.append("".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" stroke="{BLUE}" stroke-width="2.2"/>'
                   for x, y in ((260, 348), (278, 346), (297, 350), (268, 365), (290, 366))))
text(279, 394, "round forms divide")
text(279, 409, "inside cells")
arrow("M279 415V432")
slender(274, 448)
text(279, 474, "free in the blood")
arrow("M150 422L212 372")
text(181, 340, "bug faeces")
text(181, 354, "enter skin")
arrow("M212 474H150")
text(181, 488, "bite")

# D predator-prey
title(376, 286, "D  Eating a host:", "Toxoplasma gondii")
box(376, 304, 130, 190, GREEN, "cat")
box(572, 304, 130, 190, BLUE, "human or prey")
text(441, 346, "sexual stage in")
text(441, 361, "the intestine")
arrow("M441 368V390")
cyst(441, 412, 13, 0)
text(441, 444, "oocyst, leaves in")
text(441, 459, "faeces and matures")
path("M617 350q8 -10 18 -2M637 362q8 -10 18 -2M620 366q8 -8 14 0", BLUE, 4)
text(637, 386, "fast division,")
text(637, 401, "then")
out.append(f'<ellipse cx="637" cy="430" rx="30" ry="17" fill="#fff" stroke="{OCHRE}" stroke-width="3"/>')
path("".join(f"M{x} {y}l6 -5" for x, y in ((617, 432), (628, 427), (628, 440), (640, 432), (641, 443), (651, 432))), BLUE, 3)
text(637, 464, "slow division in")
text(637, 479, "tissue cysts")
arrow("M508 408L570 366")
text(536, 352, "swallowed")
arrow("M570 446H508")
text(539, 464, "cat eats")
text(539, 478, "prey")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
