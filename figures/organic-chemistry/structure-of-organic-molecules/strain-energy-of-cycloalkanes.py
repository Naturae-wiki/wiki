"""Total strain energy of the cycloalkanes from 3 to 16 carbons.
Data in kcal/mol from the table in Wikipedia, "Ring strain", converted with 1 kcal = 4.184 kJ.
Used by organic-chemistry/structure-of-organic-molecules/cycloalkanes-and-ring-strain."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

KCAL = {3: 27.5, 4: 26.3, 5: 6.2, 6: 0.1, 7: 6.2, 8: 9.7, 9: 12.6, 10: 12.4, 11: 11.3, 12: 4.1, 13: 5.2, 14: 1.9, 15: 1.9, 16: 2.0}
fig = Svg(660, 350)
X0, Y0, Y1, STEP = 66, 290, 40, 41.5


def Y(e):
    return Y0 - (Y0 - Y1) * e / 125


for e in (0, 25, 50, 75, 100, 125):
    fig.line(X0 - 5, Y(e), X0, Y(e), width=1.2)
    fig.text(X0 - 9, Y(e) + 5, str(e), 13, anchor="end")
fig.line(X0, Y0, X0, Y1)
fig.line(X0, Y0, 652, Y0)
for n, kcal in KCAL.items():
    e = 4.184 * kcal
    x = X0 + 10 + (n - 3) * STEP
    small = n <= 4
    fig.rect(x, Y(e), 28, max(Y0 - Y(e), 1), fill=RED if small else "#d9d2c4", stroke=RED if small else BLUE, width=1.4)
    fig.text(x + 14, Y(e) - 6, f"{e:.1f}" if e < 1 else f"{e:.0f}", 13)
    fig.text(x + 14, Y0 + 19, str(n), 13)
fig.text(360, Y0 + 44, "number of carbon atoms in the ring", 14)
fig.raw('<text transform="translate(20,165) rotate(-90)" font-size="14" fill="#2b2724" text-anchor="middle">strain energy (kJ/mol)</text>')
fig.text(172, 96, "angles squeezed to 60° and about 90°", 13, RED, "start")
fig.text(214, 200, "chair:", 13, GREEN)
fig.text(214, 216, "almost none", 13, GREEN)
fig.arrow(214, 224, 214, 268, GREEN)
fig.text(405, 146, "medium rings: eclipsing and", 13, BLUE)
fig.text(405, 163, "H···H contacts across the ring", 13, BLUE)
fig.save(__file__)
