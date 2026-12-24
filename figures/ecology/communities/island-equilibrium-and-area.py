"""Equilibrium model of island biogeography for a source pool of 200 species. Left: immigration and
extinction rates against the number of species present, with four equilibria. Right: equilibrium
number of species against area on logarithmic axes, for extinction falling as area to the power -0.3.

Used by content/ecology/communities/island-biogeography.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

P, NEAR, FAR, SMALL, LARGE = 200, 0.03, 0.01, 0.06, 0.02
GRID = "#d9d2c5"

fig = Svg(660, 350, font=13)
Y0, TOP, W = 285, 55, 255
X1, X2 = 50, 385


def lx(s):
    return X1 + W * s / P


def ly(r):
    return Y0 - (Y0 - TOP) * r / 7


fig.text(X1 + W / 2, 24, "Rates and equilibria", 14, weight="bold")
fig.text(X1 - 30, 45, "species per year", anchor="start")
for r in range(1, 8):
    fig.line(X1, ly(r), X1 + W, ly(r), GRID, 0.8)
for r in range(0, 8):
    fig.text(X1 - 8, ly(r) + 4.5, str(r), anchor="end")
for s in range(0, 201, 50):
    fig.line(lx(s), Y0, lx(s), Y0 + 5)
    fig.text(lx(s), Y0 + 20, str(s))
fig.text(X1 + W / 2, Y0 + 44, "species present, S")
for c in (NEAR, FAR):
    fig.path([(lx(0), ly(c * P)), (lx(P), ly(0))], BLUE, 2.2)
for e in (SMALL, LARGE):
    s = min(P, 7 / e)
    fig.path([(lx(0), ly(0)), (lx(s), ly(e * s))], RED, 2.2, "7 4")
fig.line(X1, Y0, X1 + W, Y0)
fig.line(X1, Y0, X1, TOP)
eq = {}
for i, (c, e) in enumerate(((NEAR, LARGE), (NEAR, SMALL), (FAR, LARGE), (FAR, SMALL))):
    s = c * P / (c + e)
    eq[i] = s
    fig.circle(lx(s), ly(e * s), 5, fill=INK, stroke=INK)
fig.line(lx(eq[1]), ly(SMALL * eq[1]) + 7, lx(eq[1]), Y0, INK, 1.2, "2 4")
fig.text(lx(14), ly(6.12), "immigration, near", color=BLUE, anchor="start")
fig.text(lx(5), ly(2.12), "far", color=BLUE, anchor="start")
fig.text(lx(122), ly(6.45), "extinction, small", color=RED, anchor="start")
fig.text(lx(196), ly(4.15), "large", color=RED, anchor="end")


def ax(a):
    return X2 + W * log10(a) / 5


def ay(s):
    return Y0 - (Y0 - TOP) * (log10(s) - 1) / (log10(300) - 1)


fig.text(X2 + W / 2, 24, "Equilibrium and area", 14, weight="bold")
fig.text(X2 - 30, 45, "species at equilibrium", anchor="start")
for s in (20, 50, 100, 200):
    fig.line(X2, ay(s), X2 + W, ay(s), GRID, 0.8)
for s in (10, 20, 50, 100, 200):
    fig.text(X2 - 8, ay(s) + 4.5, str(s), anchor="end")
for k in range(6):
    fig.line(ax(10**k), Y0, ax(10**k), Y0 + 5)
    fig.text(ax(10**k), Y0 + 20, "1" if k == 0 else "10" if k == 1 else f"10^{k}")
fig.text(X2 + W / 2, Y0 + 44, "area, km^2")
fig.line(X2, Y0, X2 + W, Y0)
fig.line(X2, Y0, X2, TOP)
fig.line(X2, ay(P), X2 + W, ay(P), INK, 1.4, "2 4")
fig.text(X2 + 8, ay(P) - 7, "source pool, 200", anchor="start")
for c, dash in ((NEAR, None), (FAR, "10 4")):
    pts = []
    for i in range(61):
        a = 10 ** (5 * i / 60)
        e = 0.12 * a**-0.3
        pts.append((ax(a), ay(c * P / (c + e))))
    fig.path(pts, BLUE, 2.2, dash)
fig.text(ax(20), ay(100), "near", color=BLUE, anchor="end")
fig.text(ax(300), ay(38), "far", color=BLUE, anchor="start")
fig.save(__file__)
