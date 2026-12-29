"""The H3 tail with its best-known marks, and the dilution and recovery of a mark over cell divisions.

Top: residues 1 to 37 of histone H3 in one-letter code. Bottom: level m of a repressive mark, halved at each
replication, then growing as dm/dt = r m (1 - m), so that m/(1 - m) is multiplied by g = exp(rT) in a cycle.
g = 20 settles at (g - 2)/(g - 1) = 0.947; g = 1.5 fades.
Used by genetics/gene-regulation-and-epigenetics/histone-modifications.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

H3 = "ARTKQTARKSTGGKAPRKQLATKAARKSAPATGGVKK"
fig = Svg(660, 440, font=13)
fig.text(330, 22, "Tail of histone H3, residues 1 to 37", 14, weight="bold")
P = lambda i: 26 + (i - 1) * 15.8
for i, c in enumerate(H3, 1):
    fig.text(P(i), 112, c, 14, weight="bold" if i in (4, 9, 14, 27, 36) else None)
fig.rect(P(37) + 10, 96, 40, 24, "#e7dfd0", INK, 1.3, 6)
fig.text(P(37) + 30, 113, "core")
# marks: residue, label above (with active genes), label below (with silent genes)
for i, s in ((4, "K4 me3"), (9, "K9 ac"), (14, "K14 ac"), (27, "K27 ac"), (36, "K36 me3")):
    fig.line(P(i), 97, P(i), 76, GREEN)
    fig.text(P(i), 70, s, color=GREEN)
for i, s in ((9, "K9 me3"), (27, "K27 me3")):
    fig.line(P(i), 118, P(i), 138, RED)
    fig.text(P(i), 152, s, color=RED)
fig.text(330, 47, "above: marks common at active genes", color=GREEN)
fig.text(330, 172, "below: marks common in silent chromatin", color=RED)

X = lambda n: 60 + n * 95
Y = lambda m: 390 - m * 150
fig.text(330, 208, "A silent mark through six replications (computed)", 14, weight="bold")
fig.line(60, 390, 640, 390)
fig.line(60, 390, 60, 232)
for n in range(7):
    fig.line(X(n), 390, X(n), 395)
    fig.text(X(n), 411, str(n))
for m in (0, 0.5, 1):
    fig.line(55, Y(m), 60, Y(m))
    fig.text(50, Y(m) + 5, f"{m:g}", anchor="end")
fig.text(330, 432, "cell cycles since the start")
fig.text(68, 228, "fraction of nucleosomes marked", anchor="start")
for g, color, dash in ((20, BLUE, None), (1.5, RED, "6 4")):
    m, pts = 18 / 19, []
    for n in range(6):
        odds = (m / 2) / (1 - m / 2)
        pts.append((X(n), Y(m)))
        for k in range(15):
            o = odds * g ** (k / 14)
            m = o / (1 + o)
            pts.append((X(n + k / 14), Y(m)))
    fig.path(pts, color, 2.2, dash)
    print(g, round(m, 3))
fig.text(X(6) - 4, 236, "strong feedback, g = 20", color=BLUE, anchor="end")
fig.text(X(6) - 4, 352, "weak feedback, g = 1.5", color=RED, anchor="end")
fig.save(__file__)
