"""Tree of nine animal phyla with four body-plan characters in columns, and three schematic body
cross-sections (no cavity, pseudocoelom, coelom). The smallest number of changes of the character
"segmented" is computed with Fitch's method for each resolution of the three-way split.
Used by zoology/animal-diversity/animal-body-plans."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

ROWS = [  # phylum, symmetry, germ layers, body cavity, segmented
    ("Sponges", "none", "–", "–", "no"),
    ("Cnidarians", "radial", "2", "–", "no"),
    ("Flatworms", "bilateral", "3", "none", "no"),
    ("Annelids", "bilateral", "3", "coelom", "yes"),
    ("Molluscs", "bilateral", "3", "coelom", "no"),
    ("Nematodes", "bilateral", "3", "pseudocoelom", "no"),
    ("Arthropods", "bilateral", "3", "coelom (reduced)", "yes"),
    ("Echinoderms", "bilateral → 5-part", "3", "coelom", "no"),
    ("Chordates", "bilateral", "3", "coelom", "yes"),
]
SEG = {r[0]: r[4] for r in ROWS}


def fitch(t):
    if isinstance(t, str):
        return {SEG[t]}, 0
    (a, m), (b, n) = map(fitch, t)
    return (a & b, m + n) if a & b else (a | b, m + n + 1)


F, A, M = "Flatworms", "Annelids", "Molluscs"
for spiral in ((F, (A, M)), (A, (F, M)), (M, (F, A))):
    tree = ("Sponges", ("Cnidarians", ((spiral, ("Nematodes", "Arthropods")), ("Echinoderms", "Chordates"))))
    print(spiral, "changes of segmentation:", fitch(tree)[1])

fig = Svg(660, 590, font=13)
y = {r[0]: 62 + 32 * i for i, r in enumerate(ROWS)}
for x, h in ((295, "Symmetry"), (408, "Layers"), (500, "Body cavity"), (615, "Segments")):
    fig.text(x, 30, h, weight="bold")
for r in ROWS:
    fig.text(140, y[r[0]] + 5, r[0], anchor="start")
    for x, v in zip((295, 408, 500, 615), r[1:]):
        fig.text(x, y[r[0]] + 5, v, color=RED if v == "yes" else INK, weight="bold" if v == "yes" else None)
T = 132


def node(x, ys):
    fig.line(x, min(ys), x, max(ys))


sp = [y[F], y[A], y[M]]
ec = [y["Nematodes"], y["Arthropods"]]
de = [y["Echinoderms"], y["Chordates"]]
for x, ys in ((106, sp), (106, ec), (106, de)):
    node(x, ys)
    for v in ys:
        fig.line(x, v, T, v)
ms, me, md = y[A], sum(ec) / 2, sum(de) / 2
node(82, [ms, me])
fig.line(82, ms, 106, ms)
fig.line(82, me, 106, me)
mp = (ms + me) / 2
node(58, [mp, md])
fig.line(58, mp, 82, mp)
fig.line(58, md, 106, md)
mb = (mp + md) / 2
node(34, [y["Cnidarians"], mb])
fig.line(34, y["Cnidarians"], T, y["Cnidarians"])
fig.line(34, mb, 58, mb)
mc = (y["Cnidarians"] + mb) / 2
node(12, [y["Sponges"], mc])
fig.line(12, y["Sponges"], T, y["Sponges"])
fig.line(12, mc, 34, mc)
for x, v, s in ((58, mb, "B"), (82, mp, "P"), (106, ms, "S"), (106, me, "E"), (106, md, "D")):
    fig.circle(x, v, 8, fill="#fbf8f2")
    fig.text(x, v + 4.5, s, weight="bold")
fig.text(330, 356, "B bilaterians · P protostomes · S spiralians · E ecdysozoans · D deuterostomes")
fig.line(12, 372, 648, 372, width=0.8)

# cross-sections: ectoderm (blue line), mesoderm (hatched dots, ochre), endoderm (green ring)
MES = "#e6cfa3"
for cx, name in ((110, "No cavity (flatworm)"), (330, "Pseudocoelom (nematode)"), (550, "Coelom (annelid)")):
    cy = 468
    fig.circle(cx, cy, 68, fill=MES, stroke=BLUE, width=5)
    if name[0] != "N":
        fig.circle(cx, cy, 52, fill="#fbf8f2", stroke=OCHRE, width=1.5)
    if name[0] == "C":
        fig.circle(cx, cy, 30, fill=MES, stroke=OCHRE, width=1.5)
        fig.rect(cx - 3, cy - 53, 6, 26, fill=MES, stroke=OCHRE, width=1)
        fig.rect(cx - 3, cy + 27, 6, 26, fill=MES, stroke=OCHRE, width=1)
    fig.circle(cx, cy, 20, fill="#fff", stroke=GREEN, width=5)
    fig.text(cx, cy + 5, "gut")
    fig.text(cx, 392, name, weight="bold")
fig.text(110, 516, "mesoderm")
fig.text(330, 508, "cavity")
fig.text(636, 416, "cavity")
fig.line(632, 421, 588, 448, width=1)
fig.line(20, 566, 44, 566, BLUE, 5)
fig.text(50, 571, "ectoderm", anchor="start")
fig.rect(180, 558, 24, 15, fill=MES, stroke=OCHRE)
fig.text(210, 571, "mesoderm", anchor="start")
fig.line(345, 566, 369, 566, GREEN, 5)
fig.text(375, 571, "endoderm", anchor="start")
fig.rect(505, 558, 24, 15, fill="#fbf8f2")
fig.text(535, 571, "fluid", anchor="start")
fig.save(__file__)
