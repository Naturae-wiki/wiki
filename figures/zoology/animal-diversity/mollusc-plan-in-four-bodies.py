"""The shared mollusc parts (shell, foot, visceral mass, mantle cavity with gill, radula) in a simplified
cap-shelled mollusc, a snail, a clam and a squid. Schematic; the snail shell is a computed logarithmic
spiral that doubles its radius each turn, r = r0 exp(b theta) with b = ln 2 / (2 pi).

Used by content/zoology/animal-diversity/molluscs.md
"""
import sys
from math import cos, exp, log, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

FOOT, VISC, CAV = "#E3C9A0", "#E6CFC8", "#C9DCE8"
fig = Svg(660, 500, font=13)


def ell(cx, cy, a, b, t0=0, t1=360, n=26):
    return [(cx + a * cos(pi * (t0 + (t1 - t0) * k / n) / 180),
             cy - b * sin(pi * (t0 + (t1 - t0) * k / n) / 180)) for k in range(n + 1)]


TAGS, LEADS = [], []


def tag(x, y, s):
    TAGS.append((x, y, s))


def lead(x1, y1, x2, y2, s):
    LEADS.append(f"M{x1},{y1}L{x2},{y2}")
    tag(x1, y1, s)


def gill(x, y, w):
    fig.path([(x + w * k / 8, y + (6 if k % 2 else -6)) for k in range(9)], BLUE, 2)


# 1 cap-shelled mollusc, head to the left
fig.text(165, 22, "Simplified plan (cap shell)", 14, weight="bold")
fig.path(ell(165, 145, 100, 80, 0, 180), "none", 0, fill=CAV, close=True)
fig.path([(214, 145), (212, 115)] + ell(165, 145, 100, 80, 58, 180, 18), INK, 1.2, fill=VISC, close=True)
fig.path(ell(165, 145, 105, 85, 0, 180), OCHRE, 6)
fig.rect(68, 145, 178, 26, fill=FOOT, rx=10)
gill(229, 132, 30)
fig.line(78, 143, 98, 134, RED, 4)
tag(150, 118, "V")
tag(160, 158, "F")
lead(285, 70, 240, 108, "C")
lead(290, 160, 250, 137, "G")
lead(45, 105, 82, 139, "R")
lead(60, 60, 95, 80, "S")

# 2 snail: computed spiral, head to the left
fig.text(495, 22, "Snail (gastropod)", 14, weight="bold")
fig.path([(385, 172), (392, 140), (420, 130), (450, 150), (590, 150), (625, 172)], INK, 1.4, fill=FOOT, close=True)
b = log(2) / (2 * pi)
cx, cy, T = 510, 97, 6 * pi
sp = [(cx + 58 * exp(b * (t - T)) * cos(t + 0.75 * pi), cy + 58 * exp(b * (t - T)) * sin(t + 0.75 * pi))
      for t in (T * k / 90 for k in range(91))]
fig.path(sp[-31:], "none", 0, fill=VISC, close=True)
fig.path([(470, 138), (452, 128), (456, 100), (472, 104), (484, 132)], INK, 1, fill=CAV, close=True)
fig.path(sp, OCHRE, 4)
gill(459, 119, 16)
fig.line(400, 137, 394, 110, INK, 2)
fig.line(410, 133, 410, 108, INK, 2)
fig.line(388, 160, 406, 154, RED, 4)
tag(505, 161, "F")
tag(530, 122, "V")
lead(440, 62, 462, 106, "C")
lead(425, 88, 459, 118, "G")
lead(362, 130, 389, 157, "R")
lead(605, 60, 554, 86, "S")

# 3 clam: seen from the left side, near valve removed
fig.text(165, 222, "Clam (bivalve)", 14, weight="bold")
fig.path(ell(165, 310, 98, 66), OCHRE, 6, fill=CAV, close=True)
fig.path([(90, 325), (62, 366), (74, 376), (125, 350)], INK, 1.4, fill=FOOT, close=True)
fig.path(ell(150, 284, 62, 34), INK, 1.2, fill=VISC, close=True)
gill(158, 340, 62)
for yy, d in ((318, 1), (296, -1)):
    fig.arrow(*((308, yy, 262, yy) if d > 0 else (256, yy, 306, yy)), color=BLUE)
fig.text(286, 338, "water in", color=BLUE)
fig.text(288, 286, "out", color=BLUE)
tag(150, 284, "V")
tag(90, 353, "F")
lead(262, 385, 226, 338, "C")
lead(185, 398, 185, 346, "G")
lead(48, 260, 82, 276, "S")
fig.text(60, 408, "no radula")

# 4 squid: head to the left, funnel below the head
fig.text(495, 222, "Squid (cephalopod)", 14, weight="bold")
fig.path([(470, 268), (560, 270), (632, 300), (560, 330), (470, 336)], INK, 1.6, fill=CAV, close=True)
fig.path([(470, 268), (560, 270), (632, 300), (470, 305)], INK, 1, fill=VISC, close=True)
fig.line(478, 271, 616, 295, OCHRE, 4)
fig.path([(470, 274), (432, 276), (424, 292), (434, 308), (470, 308)], INK, 1.4, fill="#fbf8f2", close=True)
for dy in (-12, -4, 4, 12):
    fig.path([(426, 292 + dy * 0.7), (395, 292 + dy * 1.5), (366, 290 + dy * 2.2)], INK, 5)
    fig.path([(426, 292 + dy * 0.7), (395, 292 + dy * 1.5), (367, 290 + dy * 2.2)], FOOT, 3)
fig.path([(478, 312), (440, 318), (440, 330), (478, 332)], INK, 1.4, fill=FOOT, close=True)
fig.circle(452, 288, 5, fill=INK)
fig.line(426, 299, 440, 301, RED, 4)
gill(500, 319, 46)
fig.arrow(434, 324, 392, 330, BLUE)
fig.text(388, 348, "jet", color=BLUE)
tag(520, 291, "V")
lead(455, 362, 460, 326, "F")
lead(408, 252, 394, 278, "F")
lead(575, 355, 565, 318, "C")
lead(520, 362, 524, 322, "G")
lead(468, 250, 436, 298, "R")
lead(590, 252, 572, 285, "S")

for x, y, s in ((30, 440, "S  shell (internal pen in the squid)"), (290, 440, "V  visceral mass"), (440, 440, "F  foot or parts derived from it"),
                (30, 466, "C  mantle cavity (blue area)"), (290, 466, "G  gill"), (440, 466, "R  radula in the mouth")):
    fig.text(x, y, s, anchor="start")
fig.text(30, 490, "Head to the left in each drawing. Schematic, not to scale.", anchor="start")
# letters grouped so that shared attributes are written once
fig.raw(f'<path d="{"".join(LEADS)}" stroke="{INK}" stroke-width="1"/>')
fig.raw(f'<g fill="#fbf8f2" stroke="{INK}">' + "".join(f'<circle cx="{x}" cy="{y}" r="9"/>' for x, y, _ in TAGS) + "</g>")
fig.raw(f'<g fill="{INK}" font-size="13" font-weight="bold" text-anchor="middle">'
        + "".join(f'<text x="{x}" y="{y + 4.5}">{s}</text>' for x, y, s in TAGS) + "</g>")
fig.save(__file__)
