"""Common coordination numbers and geometries with one real complex each, and a chelate ring of
ethylenediamine. Wedges point toward the reader, hashed bonds away.
Used by content/inorganic-chemistry/coordination-chemistry/coordination-compounds.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, BLUE

fig = Svg(660, 440)


def bracket(x, y, w, h, charge):
    for s in (-1, 1):
        fig.path([(x + s * (w - 7), y - h), (x + s * w, y - h), (x + s * w, y + h), (x + s * (w - 7), y + h)], INK, 1.4)
    fig.text(x + w + 5, y - h + 8, charge, 14, anchor="start")


def panel(x, y, title, metal, ligands, w, h, charge, scale=50):
    """ligands: (label, ax, ay, bond kind)"""
    atoms = [(metal, 0, 0)] + [(l, a, b) for l, a, b, _ in ligands]
    fig.molecule(atoms, [(0, i + 1, k) for i, (*_, k) in enumerate(ligands)], x, y, scale, 15, colors={0: BLUE})
    if charge:
        bracket(x, y, w, h, charge)
    fig.text(x, y - 88, title, 14, weight="bold")


panel(110, 122, "2: linear", "Ag", [("<H_3N", -1, 0, 1), ("NH_3", 1, 0, 1)], 88, 24, "+", 48)
panel(330, 122, "4: tetrahedral", "Co",
      [("Cl", 0, 1, 1), ("Cl", -0.94, -0.36, 1), ("Cl", 0.35, -0.92, "wedge"), ("Cl", 1.06, -0.32, "hash")],
      74, 68, "2−")
panel(550, 122, "4: square planar", "Pt",
      [("Cl", -0.95, 0.56, "hash"), ("Cl", 0.95, 0.56, "hash"), ("Cl", -0.95, -0.56, "wedge"), ("Cl", 0.95, -0.56, "wedge")],
      74, 50, "2−", 54)
panel(110, 330, "5: trigonal bipyramidal", "Fe",
      [("CO", 0, 1.05, 1), ("CO", 0, -1.05, 1), ("<OC", -1, 0, 1), ("CO", 0.8, 0.5, "hash"), ("CO", 0.8, -0.5, "wedge")],
      0, 0, "")
panel(330, 330, "6: octahedral", "Co",
      [("NH_3", 0, 1.1, 1), ("NH_3", 0, -1.1, 1), ("<H_3N", -0.9, 0.42, "hash"), ("NH_3", 0.9, 0.42, "hash"),
       ("<H_3N", -0.9, -0.42, "wedge"), ("NH_3", 0.9, -0.42, "wedge")], 88, 70, "3+")
R = [("M", 0, 0), ("N", 0.95, 0.88), ("", 2.05, 0.5), ("", 2.05, -0.5), ("N", 0.95, -0.88)]
p = fig.molecule(R, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 0, 1)], 550, 330, 50, 15, colors={0: BLUE})
fig.text(p[1][0], p[1][1] - 13, "H_2", 15)
fig.text(p[4][0], p[4][1] + 24, "H_2", 15)
fig.text(550, 242, "chelate ring", 14, weight="bold")
for x, s in ((110, "[Ag(NH_3)_2]^+"), (330, "[CoCl_4]^{2−}"), (550, "[PtCl_4]^{2−}")):
    fig.text(x, 212, s, 14)
for x, s in ((110, "[Fe(CO)_5]"), (330, "[Co(NH_3)_6]^{3+}"), (550, "one en ligand, two sites")):
    fig.text(x, 428, s, 14)
fig.save(__file__)
