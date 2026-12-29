"""An invented eukaryotic gene with three exons, its mature mRNA, and an invented bacterial operon.

Each row is drawn to the scale of its own bar. Lengths are the ones of the worked example.
Used by content/genetics/genes-and-genomes/gene-structure.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

EXONS = [(1, 180), (1001, 1150), (4001, 4700)]   # first and last base, counted from +1
CDS = (122, 4121)                                # first base of ATG, last base of the stop codon
OPERON = [("utr", 30), ("A", 900), ("gap", 12), ("B", 750), ("gap", 12), ("C", 600), ("utr", 60)]

mrna = sum(b - a + 1 for a, b in EXONS)
utr5 = sum(max(0, min(b, CDS[0] - 1) - a + 1) for a, b in EXONS)
utr3 = sum(max(0, b - max(a, CDS[1] + 1) + 1) for a, b in EXONS)
cds = mrna - utr5 - utr3
op_len = sum(n for _, n in OPERON)
op_cds = sum(n for k, n in OPERON if k in "ABC")
assert cds % 3 == 0
print("mRNA", mrna, "5'UTR", utr5, "CDS", cds, "3'UTR", utr3, "residues", cds // 3 - 1,
      "coding share %.1f%%" % (100 * cds / EXONS[-1][1]))
print("operon", op_len, "coding", op_cds, "%.1f%%" % (100 * op_cds / op_len))

FILL, PALE = "#9fb8c9", "#ffffff"
fig = Svg(660, 420, 13)


def bar(x, y, px, label):
    fig.line(x, y, x + px, y, width=2)
    fig.text(x + px + 7, y + 4, label, anchor="start")


def start_arrow(x, y):
    fig.line(x, y, x, y - 14, RED)
    fig.arrow(x, y - 14, x + 24, y - 14, RED)
    fig.text(x + 30, y - 10, "+1", color=RED, anchor="start")


# row 1: the gene
fig.text(14, 20, "Eukaryotic gene (DNA)", 14, weight="bold", anchor="start")
S, X, Y = 0.115, 95, 88
px = lambda n: X + S * (n - 1)
fig.line(10, Y, 58, Y)
fig.line(66, Y, 652, Y)
fig.line(55, Y + 8, 61, Y - 8)
fig.line(63, Y + 8, 69, Y - 8)
fig.rect(14, Y - 9, 34, 18, OCHRE)
fig.text(6, Y - 18, "enhancer", anchor="start")
fig.rect(X - 23, Y - 9, 23, 18, GREEN)
fig.text(X - 4, Y + 28, "promoter", anchor="end")
start_arrow(X, Y - 12)
for a, b in EXONS:
    fig.rect(px(a), Y - 7, S * (b - a + 1), 14, PALE)
    c0, c1 = max(a, CDS[0]), min(b, CDS[1])
    fig.rect(px(c0), Y - 13, S * (c1 - c0 + 1), 26, FILL)
fig.text(X, Y - 36, "exon 1: 180 bp", anchor="start")
fig.text((px(180) + px(1001)) / 2 + 2, Y - 10, "820")
fig.text((px(180) + px(1001)) / 2 + 2, Y + 16, "intron 1")
fig.text(px(1075) + 2, Y - 20, "exon 2: 150")
fig.text((px(1150) + px(4001)) / 2, Y - 10, "intron 2: 2850")
fig.text((px(4001) + px(4700)) / 2, Y - 20, "exon 3: 700")
bar(550, 20, S * 500, "500 bp")

# row 2: the mRNA
S2, Y2 = 0.45, 200
edges = [X]
for a, b in EXONS:
    edges.append(edges[-1] + S2 * (b - a + 1))
for i, (a, b) in enumerate(EXONS):
    for n, e in ((px(a), edges[i]), (px(b + 1), edges[i + 1])):
        fig.line(n, Y + 15, e, Y2 - 16, "#8a827a", 1, "4 4")
fig.text(14, 160, "mRNA", 14, weight="bold", anchor="start")
x1, x2, x3 = X + S2 * utr5, X + S2 * (utr5 + cds), X + S2 * mrna
fig.rect(X, Y2 - 7, x1 - X, 14, PALE)
fig.rect(x2, Y2 - 7, x3 - x2, 14, PALE)
fig.rect(x1, Y2 - 13, x2 - x1, 26, FILL)
for e in edges[1:3]:
    fig.line(e, Y2 - 13, e, Y2 + 13, RED, 2)
fig.circle(X - 8, Y2, 7, INK)
fig.text(X - 20, Y2 + 5, "cap", anchor="end")
fig.text(x3 + 4, Y2 + 5, "AAAA…", anchor="start")
fig.text(x1, Y2 + 28, "AUG")
fig.text(x2, Y2 + 28, "UAG")
fig.text((X + x1) / 2 - 10, Y2 + 47, f"5′ UTR: {utr5}")
fig.text((x1 + x2) / 2, Y2 + 47, f"coding: {cds}")
fig.text((x2 + x3) / 2, Y2 + 47, f"3′ UTR: {utr3}")
bar(550, 243, S2 * 100, "100 nt")

# row 3: the operon
fig.text(14, 290, "Bacterial operon (DNA)", 14, weight="bold", anchor="start")
S3, Y3 = 0.2, 335
fig.line(20, Y3, 640, Y3)
fig.rect(X - 14, Y3 - 9, 14, 18, GREEN)
fig.text(X - 6, Y3 + 28, "promoter", anchor="end")
start_arrow(X, Y3 - 13)
fig.line(X, Y3 + 54, X + S3 * op_len, Y3 + 54, BLUE, 3)
x = X
for k, n in OPERON:
    if k in "ABC":
        fig.rect(x, Y3 - 13, S3 * n, 26, FILL)
        fig.text(x + S3 * n / 2, Y3 + 5, f"gene {k}: {n}")
        fig.circle(x - 1, Y3 + 54, 4, RED, RED)
    x += S3 * n
fig.text(X + S3 * op_len / 2, Y3 + 76, "one mRNA; each dot is a separate start of translation")
bar(550, 290, S3 * 250, "250 bp")
fig.save(__file__)
