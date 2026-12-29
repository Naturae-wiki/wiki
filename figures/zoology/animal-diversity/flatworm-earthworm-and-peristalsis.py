"""Top: schematic cross-sections of a flatworm and of an earthworm. Bottom: five instants of a worm of
18 segments crawling by peristalsis, computed from constant segment volume and a stretch
1 + 0.3 sin(k(s - ct)) that travels from head to tail, with the shortest segments at rest.
Also prints the numbers of the page. Used by zoology/animal-diversity/flatworms-and-annelids."""
import sys
from math import cos, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

K, P, M = 1.4e-5, 0.21, 0.1 / 60  # cm2/(min atm), atm, mL/(cm3 min)
slab, ball = 2 * sqrt(2 * K * P / M) * 10, sqrt(6 * K * P / M) * 10  # mm
vol = 4 / 3 * pi * ball ** 3
print("slab thickness", slab, "mm; ball radius", ball, "mm, volume", vol, "mm3; 20x5x1 mm sheet / ball", 100 / vol)
print("rod diameter", 2 * sqrt(4 * K * P / M) * 10, "mm")
print("diffusion 1 mm:", 1e-6 / 2 / 2e-9, "s; 10 cm:", 1e-2 / 2 / 2e-9 / 86400, "days")
print("radius -10%: length x", 1 / 0.81, "; stretch 0.7, 1.3: radius x", 0.7 ** -.5, 1.3 ** -.5)

A, N, L = 0.3, 18, 20.0  # amplitude, segments, rest length in px
WAVE = 9 * L
k = 2 * pi / WAVE
lam = lambda s, d: 1 + A * sin(k * (s - d))  # d = c t


def head(d, n=2000):  # displacement of the head: integral of v dt = (lam - lam_min) d(ct)
    return sum(lam(0, d * (i + .5) / n) - (1 - A) for i in range(n)) * d / n


print("advance in one period / wavelength:", head(WAVE) / WAVE, "; with c = 20 mm/s:", 20 * A, "mm/s")

fig = Svg(660, 560, font=13)
MES, PAPER = "#e6cfa3", "#fbf8f2"
fig.text(160, 22, "Flatworm: solid, thin", weight="bold")
fig.raw(f'<ellipse cx="160" cy="112" rx="138" ry="30" fill="{MES}" stroke="{BLUE}" stroke-width="4"/>')
for x, rx in ((160, 20), (92, 13), (228, 13)):
    fig.raw(f'<ellipse cx="{x}" cy="108" rx="{rx}" ry="9" fill="#fff" stroke="{GREEN}" stroke-width="3"/>')
for x in (126, 194):
    fig.circle(x, 128, 5, fill=INK)
for x1, y1, x2, y2, tx, ty, s in ((92, 106, 82, 60, 78, 54, "gut branches"), (160, 106, 98, 60, 0, 0, ""),
                                  (245, 122, 262, 62, 262, 54, "solid tissue"),
                                  (126, 129, 152, 168, 160, 182, "nerve cords"), (194, 129, 168, 168, 0, 0, "")):
    fig.line(x1, y1, x2, y2, width=1)
    if s:
        fig.text(tx, ty, s)

fig.text(480, 22, "Earthworm: tube within a tube", weight="bold")
cx, cy = 480, 125
fig.circle(cx, cy, 82, fill=MES, stroke=BLUE, width=4)
fig.circle(cx, cy, 70, stroke=OCHRE, width=1.2)
fig.circle(cx, cy, 56, fill=PAPER, stroke=OCHRE, width=1.5)
fig.circle(cx, cy, 29, fill=MES, stroke=OCHRE, width=1.2)  # mesodermal coat of the gut
fig.circle(cx, cy, 22, fill="#fff", stroke=GREEN, width=5)
fig.text(cx, cy + 5, "gut")
for dy in (-36, 36):
    fig.circle(cx, cy + dy, 6, fill=RED)
fig.circle(cx, cy + 49, 4.5, fill=INK)
for s in (-1, 1):
    for x, y in ((cx + s * 72, cy + 38), (cx + s * 42, cy + 70)):
        fig.line(x, y, x + (x - cx) * .2, y + (y - cy) * .2, INK, 2.5)
for x1, y1, x2, y2, tx, ty, s, an in (
        (404, 121, 384, 100, 380, 98, "circular muscle", "end"), (418, 135, 384, 146, 380, 150, "longitudinal muscle", "end"),
        (445, 165, 384, 195, 380, 200, "coelom (fluid)", "end"), (486, 89, 566, 62, 570, 62, "vessels", "start"),
        (486, 161, 584, 68, 0, 0, "", ""), (483, 175, 566, 196, 570, 201, "nerve cord", "start"),
        (567, 167, 584, 152, 588, 156, "bristle", "start")):
    fig.line(x1, y1, x2, y2, width=1)
    if s:
        fig.text(tx, ty, s, anchor=an)

fig.line(12, 232, 648, 232, width=0.8)
fig.text(330, 254, "Crawling: the wave of thick segments runs back, the worm moves forward", weight="bold")
X0, R = 500, 11.5
track, crest = [], []
for j in range(5):
    d, y = WAVE * j / 4, 284 + 50 * j
    x = X0 + head(d) if j else X0
    free = grip = ""
    for i in range(N):
        w = sum(lam((i + (m + .5) / 20) * L, d) for m in range(20)) * L / 20
        h = R * sqrt(L / w)
        box = f"M{x - w:.1f},{y - h:.1f}h{w:.1f}v{2 * h:.1f}h{-w:.1f}z"
        if w < 0.8 * L:
            grip += box
        else:
            free += box
        if i == 0:
            track.append((x, y))
        x -= w
    fig.raw(f'<path d="{free}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
    fig.raw(f'<path d="{grip}" fill="{OCHRE}" stroke="{INK}" stroke-width="1.2"/>')
    fig.text(24, y + 5, "t = " + ("0", "T/4", "T/2", "3T/4", "T")[j], anchor="start")
for (x, y), (x2, y2) in zip(track, track[1:]):
    fig.line(x + 5, y, x2 + 5, y2, RED, 1.6, "4 4")
fig.text(606, 288, "head", color=RED)
fig.arrow(570, 316, 632, 316, RED)
fig.rect(120, 527, 22, 14, fill=OCHRE, width=1.2)
fig.text(150, 539, "short, thick, gripping the soil", anchor="start")
fig.rect(380, 527, 30, 14, fill=PAPER, width=1.2)
fig.text(418, 539, "longer, thinner, moving", anchor="start")
fig.save(__file__)
