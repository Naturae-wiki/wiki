"""Two ways of transposition, and the duplication of the target site. (a) A DNA transposon is cut out and inserted
elsewhere. (b) A retrotransposon is transcribed; its RNA is copied into DNA at a new site. (c) A staggered cut at a
made-up target sequence, filled in by copying each single strand, leaves the same short sequence on both sides;
the products are computed from the sequence.

Used by content/genetics/genes-and-genomes/transposable-elements.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

TAN = "#e8cf9d"
fig = Svg(660, 520)


def dna(x1, x2, y, color=INK):
    fig.line(x1, y - 4, x2, y - 4, color, 1.8)
    fig.line(x1, y + 4, x2, y + 4, color, 1.8)


def element(x, y, w=64, label="TE"):
    fig.rect(x, y - 11, w, 22, TAN, INK, 1.5)
    fig.text(x + w / 2, y + 5, label, 13, weight="bold")


# (a) cut and paste
fig.text(20, 24, "(a) Cut and paste: DNA transposon", anchor="start", weight="bold")
fig.text(20, 62, "donor", 13, anchor="start")
dna(66, 290, 58)
element(146, 58)
fig.arrow(178, 76, 178, 104)
fig.text(188, 95, "transposase cuts it out", 13, anchor="start")
element(146, 122)
fig.arrow(178, 140, 178, 168)
fig.text(188, 159, "and joins it to new DNA", 13, anchor="start")
fig.text(20, 192, "target", 13, anchor="start")
dna(66, 290, 188, BLUE)
element(146, 188)
fig.text(20, 236, "donor", 13, anchor="start")
dna(66, 172, 232)
dna(184, 290, 232)
fig.text(178, 262, "a gap, which the cell repairs", 13)

# (b) copy and paste
fig.text(350, 24, "(b) Copy and paste: retrotransposon", anchor="start", weight="bold")
fig.text(350, 62, "donor", 13, anchor="start")
dna(396, 640, 58)
element(486, 58)
fig.arrow(518, 76, 518, 104)
fig.text(528, 95, "transcription", 13, anchor="start")
fig.path([(486 + 64 * i / 40, 122 + (5 if i % 4 == 1 else -5 if i % 4 == 3 else 0)) for i in range(41)], RED, 2)
fig.text(478, 127, "RNA", 13, RED, "end")
fig.arrow(518, 140, 518, 168)
fig.text(528, 159, "reverse transcription", 13, anchor="start")
fig.text(350, 192, "target", 13, anchor="start")
dna(396, 640, 188, BLUE)
element(486, 188)
fig.text(350, 236, "donor", 13, anchor="start")
dna(396, 640, 232)
element(486, 232)
fig.text(518, 262, "the old copy stays in place", 13)

# (c) target-site duplication, computed
COMP = str.maketrans("ACGT", "TGCA")
left, site, right = "GATC", "CTGAA", "GGTC"
CW = 13


def strand(x, y, s, bold=False, color=INK):
    xs = " ".join(str(x + CW * i) for i in range(len(s)))      # one x for each letter
    w = ' font-weight="bold"' if bold else ""
    fig.raw(f'<text x="{xs}" y="{y}" font-size="14" fill="{color}" text-anchor="middle"{w}>{s}</text>')


fig.text(20, 306, "(c) Why the target site ends up on both sides", anchor="start", weight="bold")
rows = [(344, "target"), (406, "staggered cut"), (468, "filled in")]
for y, lab in rows:
    fig.text(20, y + 12, lab, 13, anchor="start")
x0 = 262
for yy, a, b in ((344, "5'", "3'"), (364, "3'", "5'")):
    fig.text(x0 - 14, yy, a, 13, anchor="end")
    fig.text(x0 + CW * 13, yy, b, 13, anchor="start")
strand(x0, 344, left)
strand(x0 + CW * 4, 344, site, True, RED)
strand(x0 + CW * 9, 344, right)
strand(x0, 364, left.translate(COMP))
strand(x0 + CW * 4, 364, site.translate(COMP), True, RED)
strand(x0 + CW * 9, 364, right.translate(COMP))
xl, xe, xr = 160, 296, 392          # left flank, element, right flank
# transposase leaves 5' overhangs: bottom strand on the left, top strand on the right; polymerase extends the 3' ends
bot_l, top_r = (left + site).translate(COMP), site + right
for y, filled in ((406, False), (468, True)):
    strand(xl, y, left)
    strand(xl, y + 20, left.translate(COMP))
    strand(xl + CW * 4, y + 20, site.translate(COMP), True, RED)
    strand(xr, y, site, True, RED)
    strand(xr + CW * 5, y, right)
    strand(xr + CW * 5, y + 20, right.translate(COMP))
    fig.rect(xe - 10, y - 13, 80, 40, TAN, INK, 1.5)
    fig.text(xe + 30, y + 12, "TE", 14, weight="bold")
    if filled:
        strand(xl + CW * 4, y, bot_l[4:].translate(COMP), True, BLUE)
        strand(xr, y + 20, top_r[:5].translate(COMP), True, BLUE)
        fig.text(530, y + 3, "blue: new DNA;", 13, BLUE, "start")
        fig.text(530, y + 19, f"{site} twice", 13, RED, "start")
    else:
        fig.text(530, y + 3, "single strands", 13, anchor="start")
        fig.text(530, y + 19, "left beside the TE", 13, anchor="start")
fig.save(__file__)
