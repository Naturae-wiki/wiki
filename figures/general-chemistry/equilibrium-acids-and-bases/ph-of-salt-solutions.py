"""Calculated pH of 0.10 mol/L solutions of ten salts at 25 °C, from the full charge balance and the
Ka and Kb tables of Chemistry 2e; aluminium chloride with the first step of the hydrated ion only.
Used by general-chemistry/equilibrium-acids-and-bases/acid-base-properties-of-salts."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

KW, C = 1e-14, 0.10
NH4 = KW / 1.8e-5
# label, acting ions, [(Ka list of a family of species, charge of its most protonated form)], counter-ion charge per formula
SALTS = [
    ("AlCl_3", "acidic Al(H_2O)_6^{3+}", [([1.4e-5], 3)], -3),
    ("NaH_2PO_4", "H_2PO_4^{−}: both", [([7.5e-3, 6.2e-8, 4.2e-13], 0)], 1),
    ("NH_4Cl", "acidic NH_4^{+}", [([NH4], 1)], -1),
    ("NH_4F", "NH_4^{+} beats F^{−}", [([NH4], 1), ([6.4e-4], 0)], 0),
    ("KNO_3", "none", [], 0),
    ("NH_4CH_3CO_2", "acid and base balance", [([NH4], 1), ([1.8e-5], 0)], 0),
    ("NaHCO_3", "HCO_3^{−}: both", [([4.3e-7, 4.7e-11], 0)], 1),
    ("NaCH_3CO_2", "basic CH_3CO_2^{−}", [([1.8e-5], 0)], 1),
    ("NaClO", "basic ClO^{−}", [([2.9e-8], 0)], 1),
    ("Na_2CO_3", "basic CO_3^{2−}", [([4.3e-7, 4.7e-11], 0)], 2),
]


def ph(families, counter):
    lo, hi = 0.0, 14.0
    for _ in range(60):
        mid = (lo + hi) / 2
        h = 10 ** -mid
        q = h - KW / h + C * counter
        for ks, z in families:
            t = [1.0]
            for k in ks:
                t.append(t[-1] * k / h)
            q += C * sum((z - i) * x for i, x in enumerate(t)) / sum(t)
        lo, hi = (mid, hi) if q > 0 else (lo, mid)
    return lo


fig = Svg(660, 412)
X = lambda p: 292 + (p - 2) * 32
top, step = 62, 30
bottom = top + step * len(SALTS) - 8
for p in range(2, 13):
    fig.line(X(p), top - 12, X(p), bottom, "#d9d2c5", 1)
    fig.text(X(p), bottom + 20, str(p), 13)
fig.line(X(7), top - 12, X(7), bottom, INK, 1.6)
fig.text(20, 24, "salt", 14, weight="bold", anchor="start")
fig.text(125, 24, "what acts on water", 14, weight="bold", anchor="start")
fig.text(X(4.5), 24, "← acidic", 14, RED)
fig.text(X(7), 24, "neutral", 14)
fig.text(X(9.5), 24, "basic →", 14, BLUE)
fig.text(X(7), bottom + 44, "pH of a 0.10 mol/L solution at 25 °C", 14)
for i, (name, why, fam, counter) in enumerate(SALTS):
    p, y = ph(fam, counter), top + i * step + 5
    col = INK if abs(p - 7) < 0.01 else RED if p < 7 else BLUE
    fig.text(20, y + 5, name, 14, anchor="start")
    fig.text(125, y + 5, why, 13, anchor="start")
    fig.line(X(7), y, X(p), y, col, 4)
    fig.circle(X(p), y, 5, col, col)
    fig.text(X(p) + (-10 if p < 6.99 else 10), y + 5, f"{p:.2f}", 13, col, "end" if p < 6.99 else "start")
fig.save(__file__)
