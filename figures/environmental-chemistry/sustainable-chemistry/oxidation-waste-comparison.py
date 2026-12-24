"""By-products per kilogram of cyclohexanone, from three balanced equations for the oxidation of cyclohexanol at
full yield (CrO3 with H2SO4, H2O2, O2), with the atom economies.

Used by content/environmental-chemistry/sustainable-chemistry/green-chemistry.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

KETONE, ALCOHOL, WATER = 98.145, 100.161, 18.015
CRO3, ACID, SALT, PEROXIDE, O2 = 99.994, 98.078, 392.18, 34.015, 31.998
routes = [                                  # name, salt and water per kg of ketone, atom economy
    ("CrO_3 + H_2SO_4", SALT / (3 * KETONE), 6 * WATER / (3 * KETONE),
     3 * KETONE / (3 * ALCOHOL + 2 * CRO3 + 3 * ACID)),
    ("H_2O_2, catalyst", 0, 2 * WATER / KETONE, KETONE / (ALCOHOL + PEROXIDE)),
    ("O_2, catalyst", 0, WATER / KETONE, KETONE / (ALCOHOL + O2 / 2)),
]
fig = Svg(660, 300, 14)
X, W = 150, 370
sx = W / 1.8
fig.text(X, 28, "By-products of cyclohexanol → cyclohexanone", 15, weight="bold", anchor="start")
fig.text(596, 58, "atom economy", 13)
for i, (name, salt, water, ae) in enumerate(routes):
    y = 72 + 58 * i
    fig.text(X - 10, y + 24, name, 14, anchor="end")
    if salt:
        fig.rect(X, y, salt * sx, 36, fill="#e3b7ae", stroke=RED)
        fig.text(X + salt * sx / 2, y + 23, f"Cr_2(SO_4)_3  {salt:.2f} kg", 14)
    fig.rect(X + salt * sx, y, water * sx, 36, fill="#cfe0ea", stroke=BLUE)
    if water > 0.3:
        fig.text(X + (salt + water / 2) * sx, y + 23, f"{water:.2f} kg", 13)
    else:
        fig.text(X + water * sx + 8, y + 23, f"{water:.2f} kg", 13, anchor="start")
    if not salt:
        fig.text(X + water * sx + (66 if water < 0.3 else 8), y + 23, "water", 13, BLUE, "start")
    else:
        fig.text(X + (salt + water / 2) * sx, y - 6, "water", 13, BLUE)
    fig.text(596, y + 24, f"{100 * ae:.0f}%", 16, weight="bold")
fig.line(X, 244, X + W, 244)
fig.line(X, 62, X, 244)
for k in (0, 0.5, 1, 1.5):
    fig.line(X + k * sx, 244, X + k * sx, 249)
    fig.text(X + k * sx, 265, str(k), 13)
fig.text(X + W / 2, 289, "kg of by-products per kg of product, at full yield", 13)
fig.save(__file__)
