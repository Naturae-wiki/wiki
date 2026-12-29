"""(a) Protein-coding gene number against genome size on logarithmic axes: the regressions of Hou and Lin (2009)
for non-eukaryotes and eukaryotes, with three genomes as points. (b) Approximate composition of the human genome.

Used by content/genetics/genes-and-genomes/genome-size-and-composition.md
"""
import sys
from math import log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 480)
X0, X1, Y0, Y1 = 80, 620, 300, 44          # plot box
LX, LY = (0.4, 8), (0, 5)                   # log10 of kbp and of genes


def px(lx): return X0 + (lx - LX[0]) / (LX[1] - LX[0]) * (X1 - X0)
def py(ly): return Y0 - (ly - LY[0]) / (LY[1] - LY[0]) * (Y0 - Y1)
def prok(lx): return 0.045 + 0.977 * lx
def euk(lx): return log(-46.20 + 22.22 * lx)


def curve(f, a, b, n=60): return [(px(a + (b - a) * i / n), py(f(a + (b - a) * i / n))) for i in range(n + 1)]


fig.text(X0, 24, "(a) Protein-coding genes against genome size", anchor="start", weight="bold")
for e, lab in zip(range(1, 9), ["10 kb", "100 kb", "1 Mb", "10 Mb", "100 Mb", "1 Gb", "10 Gb", "100 Gb"]):
    fig.line(px(e), Y0, px(e), Y1, "#e2dccf", 1)
    fig.text(px(e), Y0 + 18, lab, 13)
for e, lab in enumerate(["1", "10", "100", "1000", "10 000", "100 000"]):
    fig.line(X0, py(e), X1, py(e), "#e2dccf", 1)
    fig.text(X0 - 7, py(e) + 4, lab, 13, anchor="end")
fig.path([(X0, Y1), (X0, Y0), (X1, Y0)], INK, 1.4)
fig.path(curve(prok, 0.4, 4), BLUE, 2.6)
fig.path(curve(euk, log10(373), log10(3175581)), RED, 2.6)
fig.path(curve(euk, log10(3175581), 8, 20), RED, 2.2, "6 5")
fig.text(px(2.35), py(3.3), "bacteria, archaea,", 13, BLUE, "end")
fig.text(px(2.35), py(3.3) + 16, "viruses, organelles", 13, BLUE, "end")
fig.text(px(5.0), py(2.7), "eukaryotes (dashed: extrapolated)", 13, RED, "start")
for name, kb, g, dx, dy, anc in (("Trypanosoma brucei", 26000, 9068, 6, -14, "end"),
                                 ("human", 3.1e6, 20000, -8, 22, "end"),
                                 ("Australian lungfish", 43e6, 31120, 26, 26, "end")):
    fig.circle(px(log10(kb)), py(log10(g)), 5, OCHRE)
    fig.text(px(log10(kb)) + dx, py(log10(g)) + dy, name, 13, anchor=anc, italic=name.startswith("Tryp"))

fig.text(X0, 356, "(b) Human genome, about 3.1 Gb", anchor="start", weight="bold")
parts = [("LINEs", 17, "#c9a35c"), ("Alu", 11, "#dcc08a"), ("DNA", 3, "#eadbb8"), ("other TEs", 14, "#f2e8d0"),
         ("", 4, "#7f9db0"), ("", 2, RED), ("all the rest", 49, "#fff")]
assert sum(p[1] for p in parts) == 100
x, k = X0, (X1 - X0) / 100
for lab, w, c in parts:
    fig.rect(x, 384, w * k, 34, c, INK, 1.1)
    if lab and w > 5:
        fig.text(x + w * k / 2, 406, lab, 13)
    x += w * k
fig.text(X0 + 29.5 * k, 377, "DNA transposons", 13)
fig.path([(X0, 424), (X0, 430), (X0 + 45 * k, 430), (X0 + 45 * k, 424)], INK, 1.2)
fig.text(X0 + 22.5 * k, 447, "transposable elements, at least 45%", 13)
fig.line(X0 + 47 * k, 419, X0 + 47 * k, 462, INK, 1)
fig.text(X0 + 47 * k + 5, 466, "tandem repeats, about 4%", 13, BLUE, "start")
fig.line(X0 + 50 * k, 419, X0 + 50 * k, 438, INK, 1)
fig.text(X0 + 50 * k + 5, 446, "protein-coding and UTR, about 2%", 13, RED, "start")
fig.save(__file__)
