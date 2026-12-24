"""The lac operon with and without glucose and lactose: what is bound to the DNA and how much is transcribed.

Schematic, not to scale; the four states are generated from the two rules of the text.
Used by content/biochemistry/molecular-genetics/regulation-of-gene-expression.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 452, font=13)
XS = dict(site=(168, 66), prom=(240, 78), oper=(324, 58), genes=(388, 150))
LABEL = dict(site="CRP site", prom="promoter", oper="operator", genes="lacZ  lacY  lacA")
fig.text(14, 24, "Sugars present", 13, anchor="start", weight="bold")
fig.text(646, 24, "Transcription", 13, anchor="end", weight="bold")
for n, (glucose, lactose) in enumerate(((True, False), (False, False), (True, True), (False, True))):
    y = 98 + 102 * n
    activator = not glucose             # cAMP is high without glucose
    repressor = not lactose             # allolactose releases the repressor
    level = "very low" if repressor else "high" if activator else "low"
    fig.text(14, y + 2, "glucose: " + ("yes" if glucose else "no"), 13, anchor="start")
    fig.text(14, y + 22, "lactose: " + ("yes" if lactose else "no"), 13, anchor="start")
    fig.line(150, y + 12, 556, y + 12, width=2)
    for k, (x, w) in XS.items():
        fig.rect(x, y, w, 24, fill="#efe9da" if k != "genes" else "#cfe0ee", stroke="#6f6857", width=1.2)
        fig.text(x + w / 2, y + 17, LABEL[k], 13)
    if activator:
        fig.rect(161, y - 34, 80, 30, fill="#dfeadb", stroke=GREEN, rx=12)
        fig.text(201, y - 14, "CRP–cAMP", 13)
    if repressor:
        fig.rect(314, y - 34, 78, 30, fill="#f3ddd2", stroke=RED, width=2)
        fig.text(353, y - 14, "repressor", 13, weight="bold")
    else:
        fig.arrow(330, y - 14, 540, y - 14, BLUE, 4 if activator else 1.6)
    fig.text(646, y + 17, level, 14, anchor="end", weight="bold")
    if n:
        fig.line(14, y - 50, 646, y - 50, "#c9c2b0", 1)
fig.save(__file__)
