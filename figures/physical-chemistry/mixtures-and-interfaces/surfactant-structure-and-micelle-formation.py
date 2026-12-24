"""Top: dodecyl sulfate ion and a schematic section of a spherical micelle. Bottom left: surface tension against
concentration (Szyszkowski equation up to the CMC). Bottom right: free and micellised surfactant from the mass-action
model n S = S_n with n = 60. Both curves are models set to the CMC of sodium dodecyl sulfate, 8.3 mmol/L.

Used by content/physical-chemistry/mixtures-and-interfaces/surfactants-and-micelles.md
"""
import sys
from math import cos, exp, log, log10, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

ATOMS = [('', -6.68, -0.14), ('', -5.8, 0.34), ('', -4.95, -0.19), ('', -4.07, 0.29), ('', -3.22, -0.24),
         ('', -2.34, 0.24), ('', -1.49, -0.28), ('', -0.61, 0.19), ('', 0.25, -0.33), ('', 1.13, 0.15),
         ('', 1.98, -0.38), ('', 2.86, 0.1), ('O', 3.71, -0.43), ('S', 4.59, 0.05), ('O', 4.11, 0.93),
         ('O', 5.06, -0.83), ('O^−', 5.47, 0.53)]
BONDS = [(i, i + 1, 1) for i in range(13)] + [(13, 14, 2), (13, 15, 2), (13, 16, 1)]
CMC, N, RT, GAMMA, KS = 8.3, 60, 8.314462618 * 298.15, 3.3e-6, 0.842  # mmol/L, -, J/mol, mol/m2, L/mmol
Y0, Y1 = 445, 235


def axes(fig, x0, x1, fx, xt, yr, yt, xlab, title):
    def px(x, y):
        return x0 + (x1 - x0) * fx(x), Y0 + (Y1 - Y0) * (y - yr[0]) / (yr[1] - yr[0])
    fig.line(x0, Y0, x0, Y1)
    fig.line(x0, Y0, x1, Y0)
    for x in xt:
        a = px(x, 0)[0]
        fig.line(a, Y0, a, Y0 + 5)
        fig.text(a, Y0 + 20, f"{x:g}", 13)
    for y in yt:
        b = px(xt[0], y)[1]
        fig.line(x0 - 5, b, x0, b)
        fig.text(x0 - 9, b + 5, f"{y:g}", 13, anchor="end")
    fig.text((x0 + x1) / 2, 486, xlab)
    fig.text((x0 + x1) / 2, 218, title, weight="bold")
    return px


def free(total):
    """Free surfactant s from total = s + s (s/CMC)^(n-1) / n."""
    lo, hi = 0, total
    for _ in range(60):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if s + s * (s / CMC) ** (N - 1) / N < total else (lo, s)
    return s


fig = Svg(660, 500)
fig.molecule(ATOMS, BONDS, x=215, y=95, scale=30)
fig.text(140, 50, "nonpolar tail", 14, OCHRE, weight="bold")
fig.text(355, 40, "ionic head", 14, BLUE, weight="bold")
fig.text(215, 155, "dodecyl sulfate ion", 14)
cx, cy = 560, 98
for k in range(14):
    a = 2 * pi * k / 14
    pts = []
    for i in range(6):
        r, w = 58 - 9 * i, 2.4 * (-1) ** i
        pts.append((cx + r * cos(a) - w * sin(a), cy + r * sin(a) + w * cos(a)))
    fig.path(pts, OCHRE, 1.4)
    fig.circle(cx + 64 * cos(a), cy + 64 * sin(a), 6.5, "#d5e0e8", BLUE, 1.5)
fig.text(cx, 190, "micelle (section, schematic)", 13)

P = axes(fig, 50, 310, lambda c: log10(c / 0.1) / 3, (0.1, 1, 10, 100), (30, 75), range(30, 71, 10),
         "concentration / (mmol/L), log scale", "Surface tension / (mN/m)")
g = lambda c: 72 - 2 * RT * GAMMA * 1000 * log(1 + KS * min(c, CMC))
print("gamma at CMC", g(CMC), "slope per decade", -2 * RT * GAMMA * 1000 * log(10) * KS * CMC / (1 + KS * CMC))
fig.path([P(0.1 * (CMC / 0.1) ** (i / 30), g(0.1 * (CMC / 0.1) ** (i / 30))) for i in range(31)] + [P(100, g(CMC))],
         RED, 2.4)
fig.line(*P(CMC, 30), *P(CMC, 66), INK, 1.2, "2 4")
fig.text(*P(CMC, 68), "CMC", 13, weight="bold")

Q = axes(fig, 395, 645, lambda c: c / 30, range(0, 31, 5), (0, 25), range(0, 26, 5),
         "total concentration / (mmol/L)", "Concentration / (mmol/L)")
cs = [0, 4, 7] + [7.5 + 0.4 * i for i in range(13)] + [13, 15, 18, 22, 26, 30]
fig.path([Q(c, free(c) if c else 0) for c in cs], BLUE, 2.4)
fig.path([Q(c, c - free(c) if c else 0) for c in cs], GREEN, 2.4, "9 4")
fig.line(*Q(CMC, 0), *Q(CMC, 19), INK, 1.2, "2 4")
fig.text(*Q(CMC, 20), "CMC", 13, weight="bold")
fig.text(*Q(30, 6.4), "free ions", 13, BLUE, "end", "bold")
fig.text(*Q(20.5, 17), "in micelles", 13, GREEN, "end", "bold")
print("total 20:", free(20), 20 - free(20))
fig.save(__file__)
