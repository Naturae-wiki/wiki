"""Left: enthalpy of 1/2 X2 -> X-(g) for H and the halogens. Right: formation of LiH and LiF through the gaseous ions.

Data (kJ/mol): formation enthalpies from Chemistry 2e (module m68865), sublimation of Li 159.3, half bond enthalpies;
electron affinities and ionisation energy of Li from the Python package mendeleev, 1 eV = 96.485 kJ/mol.
Used by inorganic-chemistry/main-group-elements/chemistry-of-hydrogen.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

F = 96.4853
ATOM = {"H": 217.97, "F": 79.4, "Cl": 121.3, "Br": 111.88, "I": 106.76}
AFF = {"H": 0.75420, "F": 3.40119, "Cl": 3.61273, "Br": 3.36359, "I": 3.05904}
ANION = {k: ATOM[k] - AFF[k] * F for k in ATOM}
LI = 159.3 + 5.39171 * F
FORM = {"H": -90.5, "F": -616.0}


def s(v, d=0):
    return f"{v:+.{d}f}".replace("-", "−")


fig = Svg(660, 400)
fig.text(140, 22, "½ X_2(g) + e^− → X^−(g)", 14, weight="bold")
fig.text(140, 42, "ΔH / (kJ/mol)", 13)


def yl(v):
    return 185 - v * 0.55


fig.line(20, yl(0), 262, yl(0), INK, 1.3)
for i, (k, v) in enumerate(ANION.items()):
    x = 28 + i * 47
    c = RED if v > 0 else BLUE
    fig.rect(x, min(yl(0), yl(v)), 34, abs(yl(v) - yl(0)), fill="#ead2cb" if v > 0 else "#d3dfe7", stroke=c)
    fig.text(x + 17, yl(v) + (-8 if v > 0 else 18), s(v), 13)
    fig.text(x + 17, yl(0) + (18 if v > 0 else -8), k, 15, weight="bold")

fig.line(280, 20, 280, 385, "#c9c0b3", 1)


def yr(v):
    return 210 - v * 0.19


fig.text(470, 22, "From the elements to the crystal (kJ/mol)", 14, weight="bold")
fig.line(300, yr(0), 650, yr(0), "#8d857a", 1.1, "4 4")
for x0, k, c in ((300, "H", RED), (482, "F", BLUE)):
    ions, form = LI + ANION[k], FORM[k]
    for v in (0, ions, form):
        fig.line(x0, yr(v), x0 + 120, yr(v), INK if v == 0 else c, 2.4)
    fig.arrow(x0 + 26, yr(0), x0 + 26, yr(ions) + 2, INK)
    fig.arrow(x0 + 94, yr(ions), x0 + 94, yr(form) - 2, c)
    fig.text(x0 + 60, yr(ions) - 8, f"Li^+(g) + {k}^−(g)", 13)
    fig.text(x0 + 32, yr(ions / 2) + 5, s(ions), 13, anchor="start")
    fig.text(x0 + 100, yr(ions / 2) + 5, s(form - ions), 13, c, anchor="start")
    fig.text(x0 + 60, yr(form) + 18, f"Li{k}(s)", 14, c, weight="bold")
    fig.text(x0 + 60, yr(form) + 35, s(form, 1), 13)
fig.text(451, yr(0) - 8, "elements", 13)
fig.save(__file__)
