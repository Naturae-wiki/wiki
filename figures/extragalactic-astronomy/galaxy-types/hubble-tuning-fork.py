"""Hubble's tuning-fork diagram: ellipticals E0 to E7 drawn with their axis ratios b/a = 1 - n/10,
the lenticular S0 at the junction, and the unbarred (Sa, Sb, Sc) and barred (SBa, SBb, SBc) spirals
on the two prongs, with irregulars set apart. Used by extragalactic-astronomy/galaxy-types/hubble-sequence."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, BLUE, PALE

d = Diagram(800, 340)
ell = lambda x, y, a, b, fill=PALE["ochre"]: d.shapes.append(
    f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
yc, a = 170, 26
for i, n in enumerate((0, 3, 5, 7)):
    x = 50 + i * 72
    ell(x, yc, a, a * (1 - n / 10))
    d.text(x, yc + 46, f"E{n}", size=14)
    d.text(x, yc - 46, f"b/a = {1 - n / 10:.1f}", size=12, color=GREY)
# S0: thin disc plus bulge
x0 = 345
ell(x0, yc, 34, 9, PALE["grey"]); ell(x0, yc, 13, 11, PALE["ochre"])
d.text(x0, yc + 46, "S0", size=14)
d.line([(385, yc), (425, yc)])
d.line([(425, 75), (425, 265)])
for row, (yy, bar, lab) in enumerate([(75, False, "S"), (265, True, "SB")]):
    d.line([(425, yy), (450, yy)])
    for j, (stage, bulge, wind) in enumerate([("a", 12, 0.6), ("b", 8, 1.0), ("c", 5, 1.5)]):
        x = 500 + j * 110
        d.node(x, yy, r=30, fill=PALE["blue"], stroke=GREY, lw=1)
        for s in (1, -1):  # two trailing arms as quadratic curves
            ex = 0 if not bar else 20
            d.shapes.append(f'<path d="M{x + s * max(ex, bulge)} {yy} Q{x + s * 26} {yy - s * 26 * wind} '
                           f'{x - s * 4} {yy - s * 28}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
        if bar:
            d.box(x - 20, yy - 4, 40, 8, fill=PALE["ochre"], lw=1)
        d.node(x, yy, r=bulge, fill=PALE["ochre"], lw=1)
        d.text(x, yy + 44, f"{lab}{stage}", size=14)
d.text(610, 170, "bulge smaller, arms more open, more gas →", size=12, color=GREY)
d.text(160, 300, "ellipticals: rounder → flatter", size=12, color=GREY)
d.text(20, 30, "Irr: irregular galaxies, outside the fork", size=14, anchor="start")
d.save(__file__)
