"""Addition of a methylmagnesium halide to propanone: attack with magnesium on oxygen, magnesium alkoxide, alcohol after
aqueous acid; below, the products from five carbonyl partners.
Used by organic-chemistry/functional-group-chemistry/organomagnesium-and-organolithium-compounds."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE

fig = Svg(660, 520)
for x, s in ((110, "1. attack on carbon"), (355, "magnesium alkoxide"), (580, "2. after aqueous acid")):
    fig.text(x, 26, s, 14, weight="bold")
# propanone and the reagent
k = fig.molecule([("<H_3C", -0.87, 0.5), ("", 0, 0), ("O", 1, 0), ("<H_3C", -0.87, -0.5)],
                 [(0, 1, 1), (1, 2, 2), (3, 1, 1)], 120, 90, scale=44)
r = fig.molecule([("<H_3C", 0, 0), (" ", 1.25, 0), ("X", 2.25, 0)], [(0, 1, 1), (1, 2, 1)], 143, 180, scale=44)
fig.text(r[1][0], r[1][1] + 5.4, "Mg", 15, box=True)
fig.text(r[0][0] - 8, r[0][1] + 28, "δ−", 14, BLUE)
fig.text(r[1][0], r[1][1] + 28, "δ+", 14, BLUE)
c, o = k[1], k[2]
bx, by = (r[0][0] + r[1][0]) / 2 - 6, r[0][1]
fig.curved(bx, by - 5, c[0] - 8, by - 34, c[0], c[1] + 7)
fig.curved((c[0] + o[0]) / 2, c[1] - 8, (c[0] + o[0]) / 2 + 10, c[1] - 36, o[0] + 2, o[1] - 12)
fig.arrow(218, 105, 272, 105)
fig.molecule([("<H_3C", -1, 0), ("", 0, 0), ("O^−", 1, 0), ("CH_3", 0, 1), ("CH_3", 0, -1), ("MgX^+", 1.75, 0)],
             [(0, 1, 1), (1, 2, 1), (1, 3, 1), (1, 4, 1)], 366, 105, scale=40, colors={4: RED})
fig.arrow(470, 105, 512, 105)
fig.text(492, 92, "H_3O^+", 13)
fig.molecule([("<H_3C", -1, 0), ("", 0, 0), ("OH", 1, 0), ("CH_3", 0, 1), ("CH_3", 0, -1)],
             [(0, 1, 1), (1, 2, 1), (1, 3, 1), (1, 4, 1)], 588, 105, scale=40, colors={4: RED})
fig.line(30, 236, 630, 236, "#b9b0a3", 1)
fig.text(130, 264, "partner", 14, weight="bold")
fig.text(490, 264, "product after acid (R from the reagent)", 14, weight="bold")
rows = [("methanal, H_2C=O", "R–CH_2–OH", "primary alcohol"), ("another aldehyde, R'CHO", "R–CH(OH)–R'", "secondary alcohol"),
        ("ketone, R'COR''", "R–C(OH)R'R''", "tertiary alcohol"), ("ester, R'COOR''", "R_2C(OH)–R'", "tertiary, two R"),
        ("carbon dioxide, O=C=O", "R–COOH", "carboxylic acid")]
for i, (a, p, n) in enumerate(rows):
    y = 300 + 46 * i
    fig.text(30, y, a, 14, anchor="start")
    fig.arrow(236, y - 5, 330, y - 5)
    fig.text(283, y - 13, "2 RMgX" if i == 3 else "RMgX", 13, RED)
    fig.text(350, y, p, 14, anchor="start")
    fig.text(500, y, n, 14, BLUE, "start")
fig.save(__file__)
