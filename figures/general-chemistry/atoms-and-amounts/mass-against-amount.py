"""Mass against amount of substance for water, aluminium, sodium chloride and lead.

The slope of each line is the molar mass; the dashed line at 50 g shows how many moles equal masses contain.
The upper axis counts the entities. Used by
content/general-chemistry/atoms-and-amounts/amount-of-substance-and-the-mole.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

NA = 6.02214076e23
M = [("lead", "Pb", 207.2, INK, None), ("sodium chloride", "NaCl", 58.44, GREEN, "9 4"),
     ("aluminium", "Al", 26.98, RED, "3 5"), ("water", "H_2O", 18.015, BLUE, None)]
fig = Svg(660, 400, font=13)
X0, X1, Y0, Y1, NMAX, MMAX = 70, 520, 330, 78, 3.0, 60.0
px = lambda n: X0 + n / NMAX * (X1 - X0)
py = lambda m: Y0 - m / MMAX * (Y0 - Y1)

fig.rect(X0, Y1, X1 - X0, Y0 - Y1, width=1.2)
for k in range(7):
    fig.line(X0 - 5, py(10 * k), X0, py(10 * k))
    fig.text(X0 - 9, py(10 * k) + 4.5, str(10 * k), 13, anchor="end")
    n = 0.5 * k
    fig.line(px(n), Y0, px(n), Y0 + 5)
    fig.text(px(n), Y0 + 20, f"{n:.1f}", 13)
for k in range(0, 19, 3):                                  # upper axis, units of 10^23
    x = px(k * 1e23 / NA)
    fig.line(x, Y1, x, Y1 - 5)
    fig.text(x, Y1 - 10, str(k), 13)
fig.text((X0 + X1) / 2, 34, "number of entities N / 10^{23}", 13)
fig.text((X0 + X1) / 2, 376, "amount of substance n / mol", 13)
fig.raw(f'<text x="24" y="205" font-size="13" text-anchor="middle" transform="rotate(-90 24 205)" '
        f'fill="{INK}">mass m / g</text>')
fig.line(X0, py(50), X1, py(50), OCHRE, 1.4, "5 4")
fig.text(X1 + 8, py(50) + 4.5, "equal masses, 50 g", 13, OCHRE, "start")
for name, f, mm, col, dash in M:
    nend = min(NMAX, MMAX / mm)
    fig.line(px(0), py(0), px(nend), py(nend * mm), col, 2.2, dash)
    n50 = 50 / mm
    if n50 <= NMAX:
        fig.circle(px(n50), py(50), 4.5, fill=col, stroke=col)
        fig.line(px(n50), py(50), px(n50), Y0, col, 0.8, "2 4")
        end = n50 > 2.5
        fig.text(px(n50) + (-7 if end else 7), py(2.5), f"{n50:.2f} mol", 13, col, "end" if end else "start")
LABEL = {"Pb": (0.27, 41), "NaCl": (0.89, 41), "Al": (1.89, 41), "H_2O": (1.95, 27)}      # clear of all lines
for name, f, mm, col, dash in M:
    n, m = LABEL[f]
    fig.text(px(n), py(m), f"{f}: {mm:.1f}", 13, col, "start", weight="bold")
fig.text(X1 + 8, py(27), "slope of each line:", 13, INK, "start")
fig.text(X1 + 8, py(27) + 18, "molar mass in g/mol", 13, INK, "start")
fig.save(__file__)
