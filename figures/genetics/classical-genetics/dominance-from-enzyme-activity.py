"""Phenotype against gene activity for three values of the saturation constant k, and the
yellow-mouse cross with a recessive lethal allele.
Used by genetics/classical-genetics/dominance-and-multiple-alleles."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 370)
X0, Y0, W, H = 62, 300, 290, 235


def f(x, k):
    return x * (1 + k) / (x + k)


def pt(x, y):
    return X0 + W * x, Y0 - H * y


fig.text(X0 + W / 2, 24, "Product made from a given activity", weight="bold")
fig.line(X0, Y0, X0 + W, Y0)
fig.line(X0, Y0, X0, Y0 - H - 8)
for v, s in ((0, "0"), (0.5, "0.5"), (1, "1")):
    fig.text(pt(v, 0)[0], Y0 + 18, s, 13)
    fig.text(X0 - 8, pt(0, v)[1] + 5, s, 13, anchor="end")
for v, s in ((0, "aa"), (0.5, "Aa"), (1, "AA")):
    fig.text(pt(v, 0)[0], Y0 + 36, s, 14, italic=True)
fig.text(X0 + W / 2, Y0 + 60, "activity x (wild type = 1)", 13)
fig.text(X0 - 40, 46, "flux y", 13, anchor="start")
fig.line(*pt(0.5, 0), *pt(0.5, 1), width=1, dash="3 4")
for i, (k, c, d) in enumerate(((0.05, BLUE, None), (0.5, OCHRE, "8 4"), (10, RED, "2 4"))):
    fig.path([pt(j / 70, f(j / 70, k)) for j in range(71)], c, 2.2, d)
    x, y = pt(0.5, f(0.5, k))
    fig.circle(x, y, 4.5, fill=c, stroke=c)
    fig.line(220, 220 + 22 * i, 246, 220 + 22 * i, c, 2.2, d)
    fig.text(253, 225 + 22 * i, f"k = {k:g}", 13, c, "start")
    fig.text(352, 225 + 22 * i, f"{f(0.5, k):.2f}", 13, c, "end")

fig.text(352, 203, "flux of Aa", 13, anchor="end")

L, T, C = 440, 92, 92
fig.text(530, 24, "Yellow × yellow mice", weight="bold")
fig.text(L + C, 52, "gametes of one parent", 13)
for i, a in enumerate(("A^y", "A")):
    fig.text(L + C * (i + 0.5), T - 12, a, 15)
    fig.text(L - 18, T + C * (i + 0.5) + 5, a, 15)
CELL = {(0, 0): ("A^yA^y", "dies", "before birth"), (0, 1): ("A^yA", "yellow", ""),
        (1, 0): ("A^yA", "yellow", ""), (1, 1): ("AA", "agouti", "")}
for (i, j), (g, a, b) in CELL.items():
    x, y = L + C * j, T + C * i
    fig.rect(x, y, C, C, fill={"dies": "#ffffff", "yellow": "#f0d99a", "agouti": "#cfc6b8"}[a])
    fig.text(x + C / 2, y + 32, g, 15)
    fig.text(x + C / 2, y + 56, a, 13)
    if b:
        fig.text(x + C / 2, y + 73, b, 13)
        fig.line(x, y, x + 18, y + 18, RED)
        fig.line(x + C, y, x + C - 18, y + 18, RED)
fig.text(L + C, 304, "Conceived: 1 : 2 : 1", 13)
fig.text(L + C, 326, "Born: 2 yellow : 1 agouti", 13, weight="bold")
fig.save(__file__)
