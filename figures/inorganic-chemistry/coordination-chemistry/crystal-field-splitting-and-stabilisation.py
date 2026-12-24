"""Left: d levels of an octahedral ion with six d electrons, high spin and low spin.
Right: crystal field stabilisation (units of Delta) against the number of d electrons, high and low spin, with
the extra hydration enthalpy of Fe2+, Co2+, Ni2+, Cu2+ above the line Mn2+ - Zn2+, divided by 123 kJ/mol.
Used by content/inorganic-chemistry/coordination-chemistry/crystal-field-theory.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 400)


def level(x, y, occ, color):
    """occ: electrons in each orbital of the set"""
    w = 26
    x0 = x - (len(occ) * w + (len(occ) - 1) * 8) / 2
    for i, n in enumerate(occ):
        a = x0 + i * (w + 8)
        fig.line(a, y, a + w, y, color, 2.4)
        if n == 2:
            fig.arrow(a + 8, y - 2, a + 8, y - 27, INK, 1.5)
            fig.arrow(a + 18, y - 27, a + 18, y - 2, INK, 1.5)
        elif n == 1:
            fig.arrow(a + 13, y - 2, a + 13, y - 27, INK, 1.5)


def ion(x, base, D, t, e, title, sub):
    yt, ye = base + 0.4 * D, base - 0.6 * D
    level(x, yt, t, BLUE)
    level(x, ye, e, RED)
    fig.line(x - 62, base, x + 62, base, INK, 1.2, "4 4")
    fig.text(x, yt + 21, "t_{2g}", 14, BLUE)
    fig.text(x + 46, ye + 5, "e_g", 14, RED, "start")
    fig.arrow(x - 56, yt, x - 56, ye, INK, 1.4, both=True)
    fig.text(x - 63, ye + 24, "Δ", 15, INK, "end")
    fig.text(x, 24, title, 14, weight="bold")
    fig.text(x, 384, sub, 13)


ion(88, 205, 75, (2, 1, 1), (1, 1), "high spin", "Δ < P, 4 unpaired")
ion(245, 205, 185, (2, 2, 2), (0, 0), "low spin", "Δ > P, 0 unpaired")
fig.text(166, 200, "mean", 13)
X = lambda n: 372 + 26 * n
Y = lambda s: 330 - 105 * s
fig.line(X(0), Y(0), X(0), Y(2.6))
fig.line(X(0), Y(0), X(10) + 5, Y(0))
for n in range(0, 11, 2):
    fig.line(X(n), Y(0), X(n), Y(0) + 5)
    fig.text(X(n), Y(0) + 21, str(n), 13)
for k in (0, 1, 2):
    fig.line(X(0) - 5, Y(k), X(0), Y(k))
    fig.text(X(0) - 9, Y(k) + 5, str(k), 13, anchor="end")
fig.text(X(0) + 8, 57, "stabilisation / Δ", 14, anchor="start")
fig.text(X(5), 376, "number of d electrons", 14)
occ_hs = [(min(n, 3) if n <= 5 else 3 + min(n - 5, 3), max(0, min(n - 3, 2)) if n <= 5 else 2 + max(0, n - 8)) for n in range(11)]
occ_ls = [(min(n, 6), max(0, n - 6)) for n in range(11)]
S = lambda o: 0.4 * o[0] - 0.6 * o[1]
fig.path([(X(n), Y(S(occ_ls[n]))) for n in range(3, 9)], RED, 2, "7 5")
fig.path([(X(n), Y(S(occ_hs[n]))) for n in range(11)], BLUE, 2.4)
for n in range(11):
    fig.circle(X(n), Y(S(occ_hs[n])), 3.2, BLUE, BLUE)
    if 4 <= n <= 7:
        fig.circle(X(n), Y(S(occ_ls[n])), 3.2, RED, RED)
fig.text(X(6) + 10, Y(2.4) + 2, "low spin", 14, RED, "start")
fig.text(X(1) + 12, Y(1.2) - 6, "high spin", 14, BLUE)
for n, d, s in ((6, 60.9, "Fe"), (7, 95.1, "Co"), (8, 137.7, "Ni"), (9, 90.7, "Cu")):
    x, y = X(n), Y(d / 123.1)
    fig.rect(x - 5, y - 5, 10, 10, "none", GREEN, 2)
    dx, dy = {6: (-8, -9), 7: (-7, -9), 8: (15, 5), 9: (17, -2)}[n]
    fig.text(x + dx, y + dy, s, 13, GREEN)
fig.save(__file__)
