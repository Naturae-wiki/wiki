"""Assembly of a cytoplasmic intermediate filament (left) and a computed stretching curve (right).

Left: schematic, not to scale. Right: two-state model, strain = F/K + s p(F), with p the fraction of
rod converted from alpha helix to extended chain, p = 1/(1 + exp(-(F - F0)/w)); K = 3000 pN, s = 1.2,
F0 = 300 pN, w = 25 pN (illustrative values, chosen near measurements on single vimentin filaments).
Used by content/cell-biology/trafficking-and-cytoskeleton/intermediate-filaments.md.
"""
import sys
from math import exp, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

K, S, F0, W = 3000, 1.2, 300, 25


def p(f):
    return 1 / (1 + exp(-(f - F0) / W))


def strain(f):
    return f / K + S * p(f)


fig = Svg(660, 400, font=13)


def dimer(x, y, w, direction):
    """Two wound chains with a head (filled dot) at one end."""
    for ph, c in ((0, BLUE), (pi, INK)):
        fig.path([(x + w * i / 30, y + 4 * sin(ph + 6 * pi * i / 30)) for i in range(31)], c, 1.6)
    fig.circle(x if direction > 0 else x + w, y, 4, fill=RED, stroke=RED)


fig.text(150, 22, "Assembly (schematic)", weight="bold")
fig.text(20, 52, "1  dimer: two parallel chains", anchor="start")
dimer(60, 72, 150, 1)
fig.text(20, 116, "2  tetramer: antiparallel, staggered", anchor="start")
dimer(40, 136, 150, 1)
dimer(90, 150, 150, -1)
fig.text(20, 194, "3  about eight tetramers, side by side", anchor="start")
for k in range(8):
    fig.line(90, 206 + 5 * k, 210, 206 + 5 * k, BLUE if k % 2 else INK, 2.4)
fig.text(20, 276, "4  units join end to end and compact", anchor="start")
for j in range(3):
    for k in range(6):
        fig.line(30 + 82 * j, 290 + 5 * k, 118 + 82 * j if j < 2 else 276, 290 + 5 * k,
                 BLUE if (k + j) % 2 else INK, 2.4)
fig.circle(30, 350, 4, fill=RED, stroke=RED)
fig.text(42, 355, "head end of a dimer", anchor="start")
fig.text(20, 380, "the two filament ends are equivalent", anchor="start")

X0, Y0, SX, SY = 370, 340, 180, 0.44     # px per unit strain, px per pN
fig.text(500, 22, "Stretching one filament (model)", weight="bold")
fig.line(X0, Y0, X0 + 270, Y0)
fig.line(X0, Y0, X0, 60)
for s in (0, 0.5, 1.0, 1.4):
    fig.line(X0 + SX * s, Y0, X0 + SX * s, Y0 + 5)
    fig.text(X0 + SX * s, Y0 + 20, f"{100 * s:.0f}")
for f in (0, 200, 400, 600):
    fig.line(X0 - 5, Y0 - SY * f, X0, Y0 - SY * f)
    fig.text(X0 - 9, Y0 - SY * f + 5, str(f), anchor="end")
fig.text(500, 382, "extension beyond rest length (%)")
fig.text(X0 + 8, 56, "force (pN)", anchor="start")
fig.path([(X0 + SX * strain(f), Y0 - SY * f) for f in range(0, 601, 8)], RED, 2.6)
fig.text(X0 + 26, Y0 - 24, "helices stretch", anchor="start")
fig.text(X0 + 118, Y0 - SY * 300 + 38, "helices open", anchor="middle")
fig.text(X0 + 205, Y0 - SY * 500, "extended", anchor="end")
fig.text(X0 + 205, Y0 - SY * 500 + 16, "chains pulled", anchor="end")
fig.save(__file__)

if "-v" in sys.argv:
    lo, hi = 0, 600
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if strain(m) < 0.5 else (lo, m)
    n = 4000
    e = sum((lo * (i + .5) / n) * (strain(lo * (i + 1) / n) - strain(lo * i / n)) for i in range(n))
    print("F at 50%", lo, "p", p(lo), "work J for 10um", e * 1e-12 * 1e-5, "in kT310", e * 1e-17 / (1.380649e-23 * 310))
    A = pi * 25; I = pi * 1e4 / 64
    kap = 1.380649e-23 * 310 * 1e-6
    print("E stretch MPa", 3000 / A, "kappa", kap, "E bend MPa", kap / (I * 1e-36) / 1e6, "/8:", 3000 / A / 8, "strain600", strain(600), "beta", .33 / .15)
