"""Transcription bubble with a computed base-by-base match, and the processing of a eukaryotic pre-mRNA.

The template strand and the RNA are computed from the coding strand (an invented sequence).
Used by content/biochemistry/molecular-genetics/transcription.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

CODING = "GCATTGACCGTATGCTTCAGGATCGTAA"
PAIR = dict(zip("ACGT", "TGCA"))
template = "".join(PAIR[b] for b in CODING)
rna = CODING.replace("T", "U")
OPEN = range(9, 22)      # 13 separated base pairs
HYBRID = range(10, 19)   # 9 base pairs of RNA with the template

fig = Svg(660, 420, font=13)
X = lambda i: 62 + 19.5 * i
fig.text(14, 22, "Transcription bubble", 14, anchor="start", weight="bold")
fig.rect(X(8.5), 36, 19.5 * 13, 150, fill="#efe9da", stroke="#8a8371", rx=22)
fig.text(X(14.5), 30, "RNA polymerase", 13)
for i, b in enumerate(CODING):
    o = i in OPEN
    yc, yt = (58, 118) if o else (76, 108)
    fig.text(X(i), yc, b, 14, BLUE)
    fig.text(X(i), yt, template[i], 14, INK)
    if not o:
        fig.line(X(i), 81, X(i), 94, width=1)
for i in HYBRID:
    fig.line(X(i), 123, X(i), 137, RED, width=1)
    fig.text(X(i), 152, rna[i], 14, RED, weight="bold")
for k, i in enumerate(range(9, 2, -1)):
    fig.text(X(i), 163 + 6 * k, rna[i], 14, RED, weight="bold")
fig.text(X(-1) - 6, 76, "5′", 13, BLUE)
fig.text(X(28) + 4, 76, "3′", 13, BLUE)
fig.text(X(-1) - 6, 108, "3′", 13)
fig.text(X(28) + 4, 108, "5′", 13)
fig.text(X(2), 208, "5′", 13, RED)
fig.text(X(19), 152, "3′", 13, RED)
fig.text(X(22) + 6, 56, "coding strand", 13, BLUE, anchor="start")
fig.text(X(22) + 6, 130, "template strand", 13, anchor="start")
fig.arrow(X(23), 164, X(28), 164, RED)
fig.text(X(25.5), 184, "RNA grows", 13, RED)
fig.text(X(6), 218, "RNA", 13, RED)

fig.line(14, 236, 646, 236, "#b8b09c", 1)
fig.text(14, 260, "Processing in eukaryotes", 14, anchor="start", weight="bold")
def exon(x, y, w, s):
    fig.rect(x, y, w, 28, fill="#cfe0ee", stroke=BLUE)
    fig.text(x + w / 2, y + 19, s, 13)
def cap(x, y):
    fig.circle(x, y + 14, 8, fill=RED, stroke=RED)
y = 288
fig.text(14, y + 19, "pre-mRNA", 13, anchor="start")
cap(108, y)
xs = [118, 268, 438]
for n, x in enumerate(xs):
    exon(x, y, 80, f"exon {n + 1}")
for a, b, s in ((198, 268, "intron 1"), (348, 438, "intron 2")):
    fig.line(a, y + 14, b, y + 14, width=2.5)
    fig.text((a + b) / 2, y + 38, s, 13)
    fig.path([(a, y), ((a + b) / 2, y - 14), (b, y)], GREEN, 1.5, dash="4 3")
fig.text(518 + 6, y + 19, "AAAA…A", 13, anchor="start")
fig.arrow(330, 334, 330, 366)
fig.text(342, 356, "introns removed, exons joined", 13, anchor="start")
y = 376
fig.text(14, y + 19, "mRNA", 13, anchor="start")
cap(108, y)
for n in range(3):
    exon(118 + 80 * n, y, 80, f"exon {n + 1}")
fig.text(364, y + 19, "AAAA…A", 13, anchor="start")
fig.text(108, 278, "cap", 13, RED)
fig.text(552, 278, "poly(A) tail", 13)
fig.save(__file__)
