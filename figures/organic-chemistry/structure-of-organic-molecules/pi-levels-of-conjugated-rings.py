"""Pi energy levels alpha + 2 beta cos(2 pi k / N) of planar rings with N = 3 to 8 carbons (a polygon with one
corner down), filled with electrons: closed shells for 4n + 2, two unpaired electrons for 4n.
Used by organic-chemistry/structure-of-organic-molecules/aromaticity."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 330)
RINGS = [(3, "C_3H_3^+", 2), (4, "C_4H_4", 4), (5, "C_5H_5^−", 6), (6, "C_6H_6", 6), (7, "C_7H_7^+", 6), (8, "C_8H_8", 8)]
Y0, R = 150, 62     # height of the non-bonding level, pixels for 2 |beta|


def electron(x, y, up):
    s = -1 if up else 1
    fig.path([(x, y - 9 * s), (x, y + 9 * s), (x + 4 * s, y + 3 * s)], INK, 1.5)


fig.text(330, 20, "Energy of the π levels of planar rings", weight="bold")
fig.line(36, Y0, 652, Y0, "#8d857a", 1.2, "4 4")
fig.arrow(20, Y0 + 70, 20, Y0 - 70)
fig.text(27, Y0 - 78, "energy", 13)
for n, (N, name, count) in enumerate(RINGS):
    x = 82 + 103 * n
    aromatic = count % 4 == 2
    color = BLUE if aromatic else RED
    pts = [(x + 0.6 * R * sin(2 * pi * k / N), Y0 + R * cos(2 * pi * k / N)) for k in range(N)]
    fig.path(pts, "#b9b0a4", 1.2, close=True)
    shells = {}
    for p in pts:
        shells.setdefault(round(p[1], 1), []).append(p)
    left = count
    for y in sorted(shells, reverse=True):     # lowest energy first
        level = sorted(shells[y])
        in_shell = min(left, 2 * len(level))
        left -= in_shell
        for i, (px, _) in enumerate(level):
            fig.line(px - 12, y, px + 12, y, color, 3)
            up = in_shell > i
            down = in_shell > len(level) + i
            if up:
                electron(px - (4 if down else 0), y, True)
            if down:
                electron(px + 4, y, False)
    assert left == 0
    fig.text(x, 246, name, 16, weight="bold")
    fig.text(x, 268, f"{count} π electrons", 13)
    fig.text(x, 288, "4n + 2" if aromatic else "4n", 13, color, weight="bold")
    fig.text(x, 306, "closed shell" if aromatic else "2 unpaired", 13, color)
fig.text(330, 325, "C_8H_8 is drawn as if it were planar; the real molecule is not.", 13, italic=True)
fig.save(__file__)
