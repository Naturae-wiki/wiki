"""Valence-electron counts of nine complexes as stacked bars (metal electrons + ligand electrons),
by the covalent (upper bar) and ionic (lower bar) methods, against the line at 18.
Used by content/inorganic-chemistry/transition-metals-and-organometallics/eighteen-electron-rule.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

# label, group, charge, number of X functions, number of two-electron (L) functions
DATA = [("[Cr(CO)_6]", 6, 0, 0, 6), ("[Mn(CO)_5H]", 7, 0, 1, 5), ("[Fe(C_5H_5)_2]", 8, 0, 2, 4),
        ("[Ni(CO)_4]", 10, 0, 0, 4), ("[V(CO)_6]", 5, 0, 0, 6), ("[Co(C_5H_5)_2]", 9, 0, 2, 4),
        ("[PtCl_4]^{2−}", 10, -2, 4, 0), ("[W(CH_3)_6]", 6, 0, 6, 0), ("[Ni(OH_2)_6]^{2+}", 10, 2, 0, 6)]
fig = Svg(660, 470)
X = lambda n: 150 + 21 * n
fig.text(330, 20, "Upper bar: covalent count.  Lower bar: ionic count.", 14)
for i, (name, g, q, x, l) in enumerate(DATA):
    y = 52 + 42 * i
    cov, ion = (g - q, x + 2 * l), (g - x - q, 2 * x + 2 * l)
    assert sum(cov) == sum(ion)
    fig.text(140, y + 21, name, 14, anchor="end")
    for k, (m, lig) in enumerate((cov, ion)):
        yy = y + 16 * k
        fig.rect(X(0), yy, 21 * m, 15, fill=BLUE, stroke=BLUE, width=1)
        fig.rect(X(m), yy, 21 * lig, 15, fill="#efe0c4", stroke=INK, width=1)
        if m:
            fig.text(X(m / 2), yy + 12, str(m), 13, "#ffffff")
        fig.text(X(m + lig / 2), yy + 12, str(lig), 13)
    n = sum(cov)
    fig.text(X(21), y + 21, str(n), 16, INK if n == 18 else RED, weight="bold")
fig.line(X(18), 40, X(18), 430, RED, 2, "6 4")
fig.text(X(18), 36, "18", 14, RED)
fig.text(X(21), 36, "total", 13)
fig.rect(190, 441, 16, 14, fill=BLUE, stroke=BLUE)
fig.text(212, 453, "metal electrons", 13, anchor="start")
fig.rect(350, 441, 16, 14, fill="#efe0c4", stroke=INK)
fig.text(372, 453, "ligand electrons", 13, anchor="start")
fig.save(__file__)
