"""Rough ER sheet and smooth ER tubule in cross-section, drawn to one scale, with the route of a secreted protein.

Used by content/cell-biology/organelles-and-compartments/endoplasmic-reticulum.md.
Sizes: lumen 50 nm, bilayer 4 nm, ribosome 27 nm, vesicle 56 nm across (outer). Chains are schematic.
"""
import sys
from math import pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

S = 1.6  # pixels per nm
LUMEN, BILAYER, RIBO = 50 * S, 4 * S, 27 * S
FILL, WATER = "#e3c99a", "#dfe9ef"
fig = Svg(660, 384, font=13)

# sheet
x0, x1, top = 24, 440, 150
bottom = top + BILAYER + LUMEN + BILAYER
fig.rect(x0, top + BILAYER, x1 - x0, LUMEN, fill=WATER, stroke="none")
for y in (top, top + BILAYER + LUMEN):
    fig.rect(x0, y, x1 - x0, BILAYER, fill=FILL, stroke=INK, width=1)


def ribosome(x, above=True):
    """Large subunit on the membrane, small subunit away from it."""
    s = -1 if above else 1
    base = top if above else bottom
    fig.circle(x, base + s * 0.31 * RIBO, 0.31 * RIBO, fill="#c9d6b8")
    fig.raw(f'<ellipse cx="{x}" cy="{base + s * 0.81 * RIBO:.1f}" rx="{0.36 * RIBO:.1f}" ry="{0.19 * RIBO:.1f}" '
            f'fill="#a9bd90" stroke="{INK}" stroke-width="1.5"/>')


def chain(x, y0, length, amp=5):
    fig.path([(x + amp * sin(2 * pi * k / 10), y0 + length * k / 30) for k in range(31)], color=RED, width=2.2)


for x in (60, 150, 240):
    ribosome(x)
for x in (105, 195, 285):
    ribosome(x, above=False)
chain(60, top - 6, 28, 3)
chain(150, top - 6, 58)
# glycan: a small branched tree on the second chain
fig.line(153, 184, 166, 184, GREEN, 2)
fig.line(166, 184, 174, 177, GREEN, 2)
fig.line(166, 184, 174, 191, GREEN, 2)
for gx, gy in ((166, 184), (175, 176), (175, 192)):
    fig.rect(gx - 3.5, gy - 3.5, 7, 7, fill=GREEN, stroke=INK, width=1)
# folded protein held by a chaperone
fig.path([(258 + 12 * sin(3 * t / 40 * 2 * pi), 192 + 12 * sin(4 * t / 40 * 2 * pi + 1)) for t in range(61)], RED, 2)
fig.raw(f'<path d="M240,196a19,19 0 0 0 36,0l7,4a27,27 0 0 1 -50,0Z" fill="{OCHRE}" stroke="{INK}"/>')
# vesicle
r = 28 * S
vx, vy = 382, 82
fig.circle(vx, vy, r - BILAYER / 2, fill=WATER, stroke=INK, width=BILAYER + 2)
fig.circle(vx, vy, r - BILAYER / 2, stroke=FILL, width=BILAYER)
for px, py in ((vx - 14, vy + 8), (vx + 14, vy + 10), (vx, vy - 14)):
    fig.circle(px, py, 8, fill="#e5b9ae", stroke=RED)
fig.circle(382, 190, 8, fill="#e5b9ae", stroke=RED)
fig.arrow(382, 176, 382, 131)
# step numbers
for n, x, y in ((1, 42, 184), (2, 128, 198), (3, 302, 195), (4, 400, 194)):
    fig.text(x, y, str(n), size=15, weight="bold")
fig.text(24, 24, "CYTOSOL", anchor="start", weight="bold")
fig.text(342, 215, "LUMEN", weight="bold", color=BLUE)
fig.text(150, 92, "ribosomes, 27 nm")
fig.text(320, 28, "vesicle", anchor="end")

# tubule cross-section at the same scale
tx, ty, ri = 560, (top + bottom) / 2, LUMEN / 2
fig.circle(tx, ty, ri + BILAYER / 2, fill=WATER, stroke=INK, width=BILAYER + 2)
fig.circle(tx, ty, ri + BILAYER / 2, stroke=FILL, width=BILAYER)
fig.arrow(tx - ri + 1, ty, tx + ri - 1, ty, both=True, color=BLUE)
fig.text(tx, ty - 7, "50 nm", color=BLUE)
fig.text(tx, 124, "smooth tubule,")
fig.text(tx, 140, "cut across")
fig.text(tx, 266, "lipid synthesis,")
fig.text(tx, 282, "Ca^{2+} store")
fig.text(24, 310, "rough sheet, cut through", anchor="start")
fig.line(330, 288, 330 + 50 * S, 288, width=2.5)
fig.text(370, 280, "50 nm")
# key
for k, (a, b) in enumerate((("1  chain enters through the translocon", "2  glycan (squares) added, signal cut off"),
                            ("3  folding, held by a chaperone (cup)", "4  exit in a vesicle to the Golgi"))):
    fig.text(24, 342 + 22 * k, a, anchor="start")
    fig.text(340, 342 + 22 * k, b, anchor="start")
fig.save(__file__)
