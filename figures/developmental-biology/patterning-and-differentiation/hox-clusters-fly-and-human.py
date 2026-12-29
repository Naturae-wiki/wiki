"""The Hox genes of the fruit fly aligned with the 13 groups of the four human clusters.
The number of human genes is counted from the table. Used by
developmental-biology/patterning-and-differentiation/hox-genes.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

HUMAN = {"HOXA": (1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13), "HOXB": (1, 2, 3, 4, 5, 6, 7, 8, 9, 13),
         "HOXC": (4, 5, 6, 8, 9, 10, 11, 12, 13), "HOXD": (1, 3, 4, 8, 9, 10, 11, 12, 13)}
CHROM = {"HOXA": 7, "HOXB": 17, "HOXC": 12, "HOXD": 2}
FLY = [("lab", 1, 1), ("pb", 2, 2), ("Dfd", 4, 4), ("Scr", 5, 5), ("Antp", 6, 6), ("Ubx", 7, 7), ("abd-A", 8, 8), ("Abd-B", 9, 13)]
fig = Svg(660, 370, font=13)
X0, S, BW, BH = 118, 41, 35, 26
cx = lambda g: X0 + S * (g - 1) + BW / 2
tone = lambda g: OCHRE if g <= 3 else GREEN if g <= 5 else BLUE if g <= 8 else RED

fig.text(X0, 20, "acts nearer the head", anchor="start")
fig.text(X0 + 13 * S - 6, 20, "acts nearer the tail", anchor="end")
fig.arrow(X0 + 140, 16, X0 + 13 * S - 145, 16)
Y = 52
fig.text(12, Y + 18, "Fruit fly", anchor="start", weight="bold")
for name, a, b in FLY:
    x = cx(a) - BW / 2 - 2
    fig.rect(x, Y, cx(b) + BW / 2 + 2 - x, BH, stroke=tone(a), width=2)
    fig.text((cx(a) + cx(b)) / 2, Y + 18, name, color=tone(a), italic=True)
yb = Y + BH + 10
for a, b, name in ((1, 6, "Antennapedia complex"), (7, 13, "Bithorax complex")):
    fig.line(cx(a) - 17, yb, cx(b) + 17, yb, INK, 1.2)
    fig.text((cx(a) + cx(b)) / 2, yb + 17, name)
fig.text(12, 144, "Group", anchor="start")
for g in range(1, 14):
    fig.text(cx(g), 144, str(g), weight="bold")
for i, (name, genes) in enumerate(HUMAN.items()):
    y = 158 + 42 * i
    fig.text(12, y + 12, name, anchor="start", weight="bold", italic=True)
    fig.text(12, y + 28, f"chromosome {CHROM[name]}", anchor="start", size=13)
    fig.line(cx(1) - 10, y + BH / 2, cx(13), y + BH / 2, INK, 1.2)
    for t in dict.fromkeys(map(tone, genes)):          # one path of boxes per colour
        d = "".join(f"M{cx(g) - BW / 2:g} {y}h{BW}v{BH}h-{BW}z" for g in genes if tone(g) == t)
        fig.raw(f'<path d="{d}" fill="#fbf8f2" stroke="{t}" stroke-width="2"/>')
    for g in genes:
        fig.text(cx(g), y + 18, f"{name[-1]}{g}", color=tone(g))
n = sum(map(len, HUMAN.values()))
fig.text(330, 346, f"Humans: {len(HUMAN)} clusters with {n} genes in all. A line without a box is a lost gene.")
fig.save(__file__)
print(n)
