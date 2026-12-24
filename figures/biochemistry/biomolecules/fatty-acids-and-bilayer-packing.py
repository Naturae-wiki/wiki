"""Stearic and oleic acid as skeletal formulas, and why one-chain amphiphiles give micelles and two-chain
phospholipids give bilayers: packing parameter p = v/(a l) computed for chains of 16 carbons.

Used by content/biochemistry/biomolecules/lipids.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, INK, RED, Svg

fig = Svg(660, 450)


def acid(x, y, cis):
    """C18 acid; horizontal zigzag, with a cis double bond between C9 and C10 if asked."""
    s, h = 0.866, 0.25
    pts = [(-s * k, h * (-1) ** k) for k in range(9)]  # C1 ... C9
    if cis:
        # C9=C10 parallel to the axis of the kink; C8 and C11 on the same side
        x9, y9 = pts[8]
        pts.append((x9 - 1, y9))
        d1, d2 = (-0.5, -0.866), (-1, 0)
        for k in range(8):
            d = (d1, d2)[k % 2]
            pts.append((pts[-1][0] + d[0], pts[-1][1] + d[1]))
        pts[8:9] = [(x9, y9)]
    else:
        pts = [(-s * k, h * (-1) ** k) for k in range(18)]
    atoms = [("", *q) for q in pts] + [("O", 0, 1.25), ("OH", s, -0.25)]
    bonds = [(k, k + 1, 2 if cis and k == 8 else 1) for k in range(17)] + [(0, 18, 2), (0, 19, 1)]
    return fig.molecule(atoms, bonds, x, y, 17, 13)


acid(170, 70, False)
fig.text(170, 22, "stearic acid, saturated: straight chain", 14, BLUE, weight="bold")
p = acid(500, 85, True)
fig.text(495, 22, "oleic acid, cis C9=C10: bent chain", 14, RED, weight="bold")
fig.text(p[8][0] + 2, p[8][1] - 8, "9", 13, RED)
fig.text(p[9][0] - 2, p[9][1] - 8, "10", 13, RED)
fig.line(10, 162, 650, 162, INK, 0.8)


def dots(points, c, w):
    d = "".join(f"M{x:.0f},{y:.0f}h0" for x, y in points)
    fig.raw(f'<path d="{d}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')


def tails(lines):
    d = "".join(f"M{a:.0f},{b:.0f}L{c:.0f},{e:.0f}" for a, b, c, e in lines)
    fig.raw(f'<path d="{d}" stroke="{INK}" stroke-width="1.6" fill="none"/>')


N, A = 16, 0.64                 # carbons in a chain, area of the head in nm2
V, L = 0.0274 + 0.0269 * N, 0.154 + 0.1265 * N  # nm3, nm
one, two = V / (A * L), 2 * V / (A * L)
cx, cy, r = 165, 292, 66
ang = [2 * pi * k / 18 for k in range(18)]
tails([(cx + r * cos(t), cy + r * sin(t), cx + 14 * cos(t), cy + 14 * sin(t)) for t in ang])
dots([(cx + r * cos(t), cy + r * sin(t)) for t in ang], BLUE, 15)
fig.text(cx, 188, "one chain: micelle", 14, BLUE, weight="bold")
fig.text(cx, 400, f"p = {one:.2f}, below 1/3", 14)
xs = [385 + 19 * k for k in range(13)]
tails([(x + s, 248, x + s, 290) for x in xs for s in (-4, 4)] + [(x + s, 336, x + s, 294) for x in xs for s in (-4, 4)])
dots([(x, y) for x in xs for y in (242, 342)], RED, 15)
fig.text(499, 188, "two chains: bilayer", 14, RED, weight="bold")
fig.text(499, 222, "water", 13)
fig.text(499, 370, "water", 13)
fig.text(499, 400, f"p = {two:.2f}, between 1/2 and 1", 14)
fig.text(330, 434, "p = v / (a l), 16-carbon chains, head area 0.64 nm^2", 13)
fig.save(__file__)
