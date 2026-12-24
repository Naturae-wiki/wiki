"""Ligand taken up per vesicle with and without receptors (a), and plasma membrane area when
endocytosis stops (b). Vesicle: outer diameter 100 nm, lumen 90 nm; 10 receptors, K_D = 1 nM.
Cell: sphere of radius 10 um, 1000 vesicles out and 1000 in per minute.
Used by content/cell-biology/trafficking-and-cytoskeleton/endocytosis-and-exocytosis.md
"""
import sys
from math import log10, pi
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

VOL = pi / 6 * 0.09**3 * 1e-15                      # litres
fluid = lambda c: c * 1e-9 * VOL * 6.02214e23       # c in nM
bound = lambda c: 10 * c / (c + 1)
f = Svg(660, 370, 13)
f.text(14, 22, "a  Molecules of ligand per vesicle", 14, anchor="start", weight="bold")
X = lambda lc: 60 + (lc + 2) * 38
Y = lambda ln: 310 - (ln + 6) * 32
f.line(60, 45, 60, 310)
f.line(60, 310, 326, 310)
for k in range(-2, 6, 2):
    f.line(X(k), 310, X(k), 315)
    f.text(X(k), 331, f"10^{{{k}}}")
for k in range(-6, 3, 2):
    f.line(55, Y(k), 60, Y(k))
    f.text(52, Y(k) + 5, f"10^{{{k}}}", anchor="end")
f.text(190, 356, "ligand outside / nM")
P = [-2 + 7 * i / 70 for i in range(71)]
f.path([(X(p), Y(log10(bound(10**p)))) for p in P], BLUE, 2.4)
f.path([(X(p), Y(log10(fluid(10**p)))) for p in P], RED, 2.4, dash="7 4")
f.text(150, 72, "bound to 10 receptors", color=BLUE)
f.text(322, 226, "in the fluid only", color=RED, anchor="end")
f.line(X(0), Y(log10(bound(1))), X(0), Y(log10(fluid(1))), INK, 1, "2 4")
f.text(X(0) + 8, 135, f"{bound(1) / fluid(1) / 1e4:.1f} × 10^4 times", anchor="start")
f.text(350, 22, "b  Area of the plasma membrane", 14, anchor="start", weight="bold")
T = lambda t: 400 + t * 11.5
A = lambda a: 310 - (a - 1000) * 0.28
A0 = 4 * pi * 100
s = 1000 * pi * 0.1**2
f.line(400, 45, 400, 310)
f.line(400, 310, 640, 310)
for t in range(0, 21, 5):
    f.line(T(t), 310, T(t), 315)
    f.text(T(t), 331, str(t))
for a in range(1000, 1801, 200):
    f.line(395, A(a), 400, A(a))
    f.text(392, A(a) + 5, str(a), anchor="end")
f.text(515, 356, "time / min")
f.text(408, 52, "area / µm^2", anchor="start")
f.path([(T(0), A(A0)), (T(20), A(A0))], BLUE, 2.4)
f.path([(T(5), A(A0)), (T(20), A(A0 + 15 * s))], RED, 2.4, dash="7 4")
f.text(520, A(A0) + 20, "uptake = secretion", color=BLUE)
f.text(535, 130, "uptake stops", color=RED, anchor="end")
f.text(535, 147, "at 5 min", color=RED, anchor="end")
f.save(__file__)
