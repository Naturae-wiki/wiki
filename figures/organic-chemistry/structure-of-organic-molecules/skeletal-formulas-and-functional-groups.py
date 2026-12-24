"""Left: 3-methylbutan-1-ol as structural, condensed and skeletal formula.
Right: vanillin as a skeletal formula with its functional groups labelled.
Used by organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400)
fig.text(165, 22, "One molecule, three drawings", weight="bold")
fig.text(500, 22, "One molecule, four functional groups", weight="bold")
fig.line(330, 12, 330, 388, "#b9b0a4", 1)

# structural formula: every atom and bond
s = 36
C = {1: (0, 0), 2: (1, 0), 3: (2, 0), 4: (3, 0), 5: (1, -1)}
atoms = [("C", *C[i]) for i in range(1, 6)] + [("O", 4, 0), ("H", 5, 0)]
bonds = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (1, 4, 1), (3, 5, 1), (5, 6, 1)]
for c, places in {0: [(-1, 0), (0, 1), (0, -1)], 1: [(1, 1)], 2: [(2, 1), (2, -1)], 3: [(3, 1), (3, -1)],
                  4: [(0.2, -1.6), (1, -2), (1.8, -1.6)]}.items():
    for q in places:
        atoms.append(("H", *q))
        bonds.append((c, len(atoms) - 1, 1))
fig.molecule(atoms, bonds, 170, 110, scale=s)
fig.text(165, 198, "structural formula", 13, italic=True)
fig.text(165, 240, "(CH_3)_2CHCH_2CH_2OH", 16)
fig.text(165, 262, "condensed formula", 13, italic=True)
A = [("", -1.51, 0.64), ("", -0.73, 0.02), ("", -0.87, -0.97), ("", 0.2, 0.39), ("", 0.99, -0.23), ("OH", 1.92, 0.15)]
B = [(0, 1, 1), (1, 2, 1), (1, 3, 1), (3, 4, 1), (4, 5, 1)]
fig.molecule(A, B, 160, 320, scale=42)
fig.text(165, 384, "skeletal formula", 13, italic=True)

# vanillin
V = [("O", 2.3, -0.81), ("", 1.96, 0.13), ("", 0.98, 0.31), ("", 0.64, 1.25), ("", -0.35, 1.42), ("", -0.99, 0.65),
     ("<HO", -1.98, 0.83), ("", -0.65, -0.29), ("O", -1.29, -1.05), ("", -0.95, -1.99), ("", 0.33, -0.46)]
W = [(0, 1, 2), (1, 2, 1), (2, 3, 1), (3, 4, 2), (4, 5, 1), (5, 6, 1), (5, 7, 2), (7, 8, 1), (8, 9, 1), (7, 10, 1), (10, 2, 2)]
p = fig.molecule(V, W, 495, 200, scale=46, colors={0: RED, 6: BLUE, 8: GREEN})
fig.text(p[6][0] + 8, p[6][1] - 18, "hydroxyl", 13, BLUE)
fig.text(p[6][0] + 8, p[6][1] - 34, "(on a ring: phenol)", 13, BLUE)
fig.text(p[0][0] - 2, p[0][1] + 26, "carbonyl", 13, RED)
fig.text(p[0][0] - 2, p[0][1] + 42, "(CHO: aldehyde)", 13, RED)
fig.text(p[8][0] - 14, p[8][1] + 8, "ether", 13, GREEN, "end")
fig.text(p[3][0] + 14, p[3][1] - 6, "aromatic ring", 13, OCHRE, "start")
fig.text(500, 366, "vanillin, C_8H_8O_3", 15)
fig.text(500, 384, "each corner and free line end is a carbon", 13, italic=True)
fig.save(__file__)
