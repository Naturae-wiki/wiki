"""Lower respiratory tract: lobes and airways from the front, one acinus, and the wall of an alveolus.

Left: the right lung is on the left of the drawing, as in a person seen from the front. The small
airways are drawn by a recursive branching rule and are only illustrative. Right: the last airways
with alveoli, and the layers an oxygen molecule crosses. Schematic, not to scale.
Used by content/anatomy/cardiorespiratory-system/lower-respiratory-tract.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/cardiorespiratory-system/lower-airways.py
"""
from math import cos, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 470
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
B, S = ' font-weight="bold"', ' font-size="11"'


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, col, w=1.5, fill="none", op=1, extra=""):
    out.append(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{extra}/>')


twigs = {}


def branch(x, y, ang, length, w):
    """Draw a twig and two smaller ones at its end."""
    x2, y2 = x + length * cos(radians(ang)), y + length * sin(radians(ang))
    twigs[w] = twigs.get(w, "") + f"M{x:.0f} {y:.0f}L{x2:.0f} {y2:.0f}"
    if w > 1:
        for da in (-32, 30):
            branch(x2, y2, ang + da, length * .8, w - 1)


# ---- lungs
text(180, 18, "Airways and lobes from the front", extra=B)
path("M128 96C96 84 52 150 34 240C24 296 20 340 26 372C60 350 112 344 150 362C156 300 152 250 150 200C150 160 150 106 128 96Z", INK, 1.5, OCHRE, .15)
path("M226 96C258 84 304 150 322 240C332 296 338 340 332 376C300 354 256 350 218 368C210 356 206 346 210 340C250 330 246 272 211 248"
     "C206 200 204 106 226 96Z", INK, 1.5, OCHRE, .15)
path("M46 206L151 212M30 284L112 352", INK, 1.5, extra=' stroke-dasharray="6 4"')     # right: horizontal, oblique
path("M322 240L244 356", INK, 1.5, extra=' stroke-dasharray="6 4"')            # left: oblique
# trachea, main and lobar bronchi
path("M180 60V166", BLUE, 13)
path("M180 60V166", "#fff", 8)
for y in range(68, 162, 11):
    path(f"M175 {y}H185", BLUE, 2.5)
path("M180 166L142 200M180 166L230 208", BLUE, 8)
path("M160 184L120 168M142 200L112 236M142 200L104 292M230 208L254 168M230 208L262 288", BLUE, 5)
for x, y, a, n in [(120, 168, 215, 3), (120, 168, 285, 3), (112, 236, 160, 3), (104, 292, 95, 3), (104, 292, 150, 3),
                   (254, 168, 325, 3), (254, 168, 255, 3), (262, 288, 40, 3), (262, 288, 85, 3)]:
    branch(x, y, a, 19, n)
for w, d in twigs.items():
    path(d, BLUE, w)
for x, y, s, a in [(180, 48, "trachea", "middle"), (176, 230, "carina", "middle")]:
    text(x, y, s, a, f' fill="{BLUE}"' + S)
path("M178 219L180 176", INK, .7)
for x, y, s, a in [(78, 398, "right lung: 3 lobes", "middle"), (282, 398, "left lung: 2 lobes", "middle")]:
    text(x, y, s, a, B)
for x, y, s in [(22, 130, "upper"), (40, 270, "middle"), (30, 348, "lower"), (306, 130, "upper"), (336, 330, "lower")]:
    text(x, y, s, "start", S)
path("M206 416L234 306", INK, .7)
text(200, 430, "cardiac notch", "middle", S)
text(180, 456, "dashed: fissures between lobes", extra=S)

path("M372 10V460", INK, .6)
# ---- acinus
text(526, 18, "The last airways", extra=B)
path("M400 60H470", BLUE, 12)
path("M400 60H472", "#fff", 8)
text(434, 44, "terminal bronchiole", extra=S)
path("M470 60L540 92M540 92L598 74M540 92L590 128", BLUE, 12)
path("M468 60L540 92M540 92L598 74M540 92L590 128", "#fff", 8)
for x, y in [(500, 62), (520, 98), (548, 74), (572, 66), (604, 60), (618, 76), (606, 90), (580, 92), (554, 118), (574, 136), (594, 144), (608, 130), (600, 112)]:
    out.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{GREEN}" fill-opacity=".3" stroke="{GREEN}" stroke-width="1.5"/>')
text(470, 116, "respiratory", extra=S)
text(470, 130, "bronchiole", extra=S)
path("M480 104L496 76", INK, .7)
text(646, 112, "alveoli", extra=f' fill="{GREEN}"' + B)

# ---- wall
text(526, 186, "Wall between air and blood", extra=B)
path("M404 212H652V282H560C540 282 530 292 516 292C500 292 494 282 476 282H404Z", GREEN, 0, GREEN, .1)
text(424, 234, "air in the", "start", S)
text(424, 248, "alveolus", "start", S)
path("M404 285H480M552 285H652", GREEN, 5)
path("M480 285C486 262 546 262 552 285C552 304 480 304 480 285Z", INK, 1, OCHRE, .7)
for x, y in [(500, 280), (514, 274), (530, 281), (517, 288)]:
    out.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#fff" stroke="{INK}" stroke-width=".8"/>')
path("M404 299H652", INK, 2, extra=' stroke-dasharray="2 4"')
path("M404 306H652", RED, 4)
path("M404 308H652V368H404Z", RED, 0, RED, .12)
path("M404 370H652", RED, 4)
for x in (430, 530, 606):
    out.append(f'<ellipse cx="{x}" cy="340" rx="24" ry="11" fill="{RED}" fill-opacity=".6"/>')
text(480, 344, "blood", extra=S)
path("M606 236V316", BLUE, 2.5)
path("M600 314L606 326L612 314Z", BLUE, 1, BLUE)
text(598, 246, "oxygen", "end", f' fill="{BLUE}"' + S)
for y, s, col in [(394, "green line: thin type I cell", GREEN), (411, "ochre: type II cell, makes surfactant", OCHRE), (428, "dotted: basement membrane", INK), (445, "red lines: capillary endothelium", RED)]:
    text(404, y, s, "start", f' fill="{col}"' + S)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
