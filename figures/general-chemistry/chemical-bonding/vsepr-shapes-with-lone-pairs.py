"""Shapes predicted by VSEPR for 4, 5 and 6 electron domains, with 0 to 3 lone pairs on the central atom.

Stereo drawings: plain lines lie in the plane of the page, wedges point toward the reader, hashes away.
Used by content/general-chemistry/chemical-bonding/vsepr-theory.md
"""
import sys
from math import atan2, degrees, hypot
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, INK, Svg

# (x, y, kind) of each domain on the page, y upward
TETRA = [(0, 1, "line"), (-0.94, -0.33, "line"), (0.3, -0.9, "wedge"), (0.9, -0.33, "hash")]
BENT = [(-0.5, 0.75, ""), (0.5, 0.75, ""), (-0.8, -0.6, "line"), (0.8, -0.6, "line")]
TBP = [(-1, 0, "line"), (0.84, -0.44, "wedge"), (0.84, 0.44, "hash"), (0, 1, "line"), (0, -1, "line")]
OCT = [(0, -1, "line"), (0, 1, "line"), (-0.92, -0.4, "wedge"), (0.92, -0.4, "wedge"),
       (-0.92, 0.4, "hash"), (0.92, 0.4, "hash")]
# centre, end atom, formula, shape, domains, indices of the lone pairs
ROWS = [
    ("4 domains", "109.5°", [
        ("C", "H", "CH_4", "tetrahedral", TETRA, []),
        ("N", "H", "NH_3", "trigonal pyramidal", TETRA, [0]),
        ("O", "H", "H_2O", "bent", BENT, [0, 1])]),
    ("5 domains", "90°, 120°", [
        ("P", "F", "PF_5", "trigonal bipyramidal", TBP, []),
        ("S", "F", "SF_4", "seesaw", TBP, [0]),
        ("Br", "F", "BrF_3", "T-shaped", TBP, [1, 2]),
        ("I", "Cl", "ICl_2^−", "linear", TBP, [0, 1, 2])]),
    ("6 domains", "90°", [
        ("S", "F", "SF_6", "octahedral", OCT, []),
        ("Br", "F", "BrF_5", "square pyramidal", OCT, [0]),
        ("Xe", "F", "XeF_4", "square planar", OCT, [0, 1])]),
]
fig = Svg(660, 530)
plain, wedges, hashes, labels = [], [], [], []  # collected and written once, to keep the file small


def bond(x1, y1, x2, y2, kind):
    d = hypot(x2 - x1, y2 - y1)
    nx, ny = -(y2 - y1) / d, (x2 - x1) / d
    if kind == "line":
        plain.append(f"M{x1:.0f},{y1:.0f}L{x2:.0f},{y2:.0f}")
    elif kind == "wedge":
        wedges.append(f"M{x1:.0f},{y1:.0f}L{x2 + 4.5 * nx:.0f},{y2 + 4.5 * ny:.0f}L{x2 - 4.5 * nx:.0f},{y2 - 4.5 * ny:.0f}Z")
    else:
        for k in range(1, 7):
            px, py, h = x1 + k / 6 * (x2 - x1), y1 + k / 6 * (y2 - y1), 4.5 * k / 6
            hashes.append(f"M{px + h * nx:.1f},{py + h * ny:.1f}L{px - h * nx:.1f},{py - h * ny:.1f}")


def lone_pair(x, y, ux, uy):
    angle = degrees(atan2(-uy, ux))
    fig.raw(f'<g transform="translate({x:.0f} {y:.0f}) rotate({angle:.0f})" fill="{BLUE}">'
            f'<ellipse cx="27" cy="0" rx="16" ry="9" fill="#dfe7ec" stroke="{BLUE}" stroke-dasharray="3 2"/>'
            '<circle cx="30" cy="-3.5" r="2"/><circle cx="30" cy="3.5" r="2"/></g>')


for k, title in enumerate(["no lone pair", "1 lone pair", "2 lone pairs", "3 lone pairs"]):
    fig.text(164 + 142 * k, 22, title, 14, weight="bold")
for r, (label, angles, cells) in enumerate(ROWS):
    y = 96 + 166 * r
    fig.line(10, y - 64, 650, y - 64, INK, 0.7)
    fig.text(8, y - 4, label, 14, anchor="start", weight="bold")
    fig.text(8, y + 14, angles, 13, anchor="start")
    for k, (centre, end, formula, name, domains, lone) in enumerate(cells):
        x = 164 + 142 * k
        for i, (ux, uy, kind) in enumerate(domains):
            d = hypot(ux, uy)
            if i in lone:
                lone_pair(x, y, ux / d, uy / d)
                continue
            labels.append((x + 47 * ux, y - 47 * uy + 5.4, end))
            bond(x + 10 * ux / d, y - 10 * uy / d, x + 47 * ux - 11 * ux / d, y - 47 * uy + 11 * uy / d, kind)
        labels.append((x, y + 5.4, centre))
        fig.text(x, y + 76, formula, 14, weight="bold")
        fig.text(x, y + 93, name, 13)
lone_pair(522, 58, 1, 0)
fig.text(576, 62, "lone pair", 13, anchor="start")
bond(536, 85, 566, 85, "wedge")
fig.text(576, 89, "toward you", 13, anchor="start")
bond(536, 112, 566, 112, "hash")
fig.text(576, 116, "away", 13, anchor="start")
fig.raw(f'<path d="{"".join(plain)}" stroke="{INK}" stroke-width="1.7"/>')
fig.raw(f'<path d="{"".join(hashes)}" stroke="{INK}" stroke-width="1.4"/>')
fig.raw(f'<path d="{"".join(wedges)}" fill="{INK}"/>')
fig.raw(f'<g font-size="15" fill="{INK}" text-anchor="middle">'
        + "".join(f'<text x="{a:.0f}" y="{b:.0f}">{t}</text>' for a, b, t in labels) + "</g>")
fig.save(__file__)
