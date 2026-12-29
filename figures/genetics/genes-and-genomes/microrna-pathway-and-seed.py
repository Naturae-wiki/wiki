"""How an animal microRNA is made, and how its seed pairs with a target messenger.

The 22-nucleotide sequence is invented; the script builds the target site and lists the pairs.
Used by content/genetics/genes-and-genomes/non-coding-rna.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

GUIDE = "UGACUAGCAUUCGGAUACGUCA"             # 5' to 3'
PAIRED = set(range(2, 9)) | set(range(13, 17))  # positions counted from the 5' end
COMP = {"A": "U", "U": "A", "G": "C", "C": "G"}
MISS = {"A": "A", "U": "C", "G": "A", "C": "C"}  # opposite bases that do not pair (no G-U either)
target = [COMP[b] if i in PAIRED else MISS[b] for i, b in enumerate(GUIDE, 1)]  # read 3' to 5'
site = "".join(reversed([target[i - 1] for i in range(2, 9)]))
print("seed 5'-%s-3', site 5'-%s-3', target 5'-%s-3'" % (GUIDE[1:8], site, "".join(reversed(target))))
print("chance sites in 1000 nt: %.4f; in 19116 such regions: %.0f" % (994 / 4 ** 7, 19116 * 994 / 4 ** 7))

fig = Svg(660, 400, 14)


def stem(x, y, w, loop=True):
    fig.line(x, y - 7, x + w, y - 7, RED, 3)
    fig.line(x, y + 7, x + w, y + 7, BLUE, 3)
    for k in range(1, int(w / 9)):
        fig.line(x + 9 * k, y - 4, x + 9 * k, y + 4, "#8a827a", 1)
    if loop:
        r, d = 13, 11
        a0 = pi - 0.57
        fig.path([(x + w + d + r * cos(a0 - 2 * a0 * k / 24), y - r * sin(a0 - 2 * a0 * k / 24))
                  for k in range(25)], INK, 2)


# pathway
fig.rect(8, 8, 372, 170, "#f1ebdd", "#8a827a", 1.2, 12)
fig.text(20, 30, "nucleus", italic=True, anchor="start")
fig.text(650, 30, "cytoplasm", italic=True, anchor="end")
y = 95
fig.path([(22, y - 28), (40, y - 18), (52, y - 7)], INK, 2)
fig.path([(22, y + 28), (40, y + 18), (52, y + 7)], INK, 2)
stem(52, y, 72)
fig.text(95, y + 56, "primary transcript")
fig.arrow(158, y, 222, y)
fig.text(190, y - 12, "Drosha")
stem(236, y, 72)
fig.text(282, y + 56, "precursor")
fig.arrow(342, y, 446, y)
fig.text(414, y - 12, "Dicer")
fig.text(414, y + 22, "export,")
fig.text(414, y + 38, "cutting")
stem(458, y, 72, False)
fig.text(494, y + 56, "duplex")
fig.arrow(540, y, 572, y)
fig.raw(f'<ellipse cx="614" cy="{y}" rx="38" ry="24" fill="#d9e3cf" stroke="{GREEN}" stroke-width="1.5"/>')
fig.line(580, y, 648, y, RED, 3)
fig.text(612, y + 56, "Argonaute")

# pairing, 5' end of the guide on the right
x0, dx, yt, yg = 600, 21, 275, 325
fig.text(20, 212, "Pairing with the target", weight="bold", anchor="start")
X = lambda i: x0 - 40 - dx * (i - 1)
fig.rect(X(8) - 11, yt - 20, 7 * dx + 1, yg - yt + 28, "#f6dcd4", RED, 1.2, 4)
for i, (g, t) in enumerate(zip(GUIDE, target), 1):
    fig.text(X(i), yt, t, color=BLUE)
    fig.text(X(i), yg, g, color=RED)
    if i in PAIRED:
        fig.line(X(i), yt + 7, X(i), yg - 17, INK, 2)
for yy, a, b, name in ((yt, "5′", "3′", "mRNA"), (yg, "3′", "5′", "miRNA")):
    fig.text(X(22) - 20, yy, a)
    fig.text(X(1) + 22, yy, b)
    fig.text(20, yy, name, anchor="start")
fig.text(X(5), 246, "seed site")
fig.text(X(8), 352, "8", 13)
fig.text(X(2), 352, "2", 13)
fig.text(X(14.5), 352, "extra pairs", 13)
fig.text(330, 384, "loss of the poly(A) tail and decay of the mRNA, less translation")
fig.save(__file__)
