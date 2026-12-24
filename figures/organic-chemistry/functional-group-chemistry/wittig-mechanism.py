"""Wittig reaction of ethanal with an ylide: resonance forms, four-membered cis and trans oxaphosphetanes and the
Z and E alkenes they give.
Used by organic-chemistry/functional-group-chemistry/wittig-reaction."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE

fig = Svg(660, 500)
fig.text(330, 26, "the ylide: two resonance forms", 14, weight="bold")
fig.text(215, 62, "Ph_3P^+–CHR^−", 16)
fig.arrow(290, 57, 360, 57, both=True)
fig.text(435, 62, "Ph_3P=CHR", 16)
RING = [("O", 0, 0), ("P", 1.15, 0), ("", 1.15, 1.15), ("", 0, 1.15)]
for y0, kind, col, ylide, alk in ((185, "cis", BLUE, "R = alkyl", "Z"), (385, "trans", RED, "R = COOR'", "E")):
    fig.text(75, y0 - 42, ylide, 14, weight="bold", color=col)
    fig.text(75, y0 - 18, "Ph_3P=CHR", 14)
    fig.text(75, y0 + 6, "+", 14)
    fig.text(75, y0 + 30, "CH_3CHO", 14)
    fig.arrow(130, y0, 190, y0)
    second = "wedge" if kind == "cis" else "hash"
    a = RING + [("Ph_3", 2.1, -0.3), ("<H_3C", -0.75, 1.75), ("R", 1.9, 1.75)]
    p = fig.molecule(a, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1), (1, 4, 1), (3, 5, "wedge"), (2, 6, second)],
                     300, y0, scale=48)
    fig.text(300, y0 + 88, f"{kind} oxaphosphetane", 14, color=col)
    fig.arrow(390, y0, 450, y0)
    fig.text(420, y0 - 14, "– Ph_3P=O", 13)
    if alk == "Z":
        q = [("<H_3C", -0.5, 0.87), ("", 0, 0), ("", 1, 0), ("R", 1.5, 0.87), ("<H", -0.5, -0.87), ("H", 1.5, -0.87)]
    else:
        q = [("<H_3C", -0.5, 0.87), ("", 0, 0), ("", 1, 0), ("H", 1.5, 0.87), ("<H", -0.5, -0.87), ("R", 1.5, -0.87)]
    fig.molecule(q, [(0, 1, 1), (1, 2, 2), (2, 3, 1), (1, 4, 1), (2, 5, 1)], 555, y0, scale=44)
    fig.text(555, y0 + 88, f"mostly {alk}", 14, color=col, weight="bold")
fig.line(30, 292, 630, 292, "#b9b0a3", 1)
fig.save(__file__)
