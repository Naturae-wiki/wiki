"""The eukaryotic lineage as a tree with two joins: an alphaproteobacterium (mitochondrion) and a
cyanobacterium (plastid of the Archaeplastida). Order of events only, not to scale.

Order and the two dates from Biology 2e "Eukaryotic Origins".
Used by content/evolutionary-biology/history-of-life/origin-of-eukaryotes.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

GREEN = "#2f6b3a"
fig = Svg(660, 375)
A, H, P, B, C = 60, 120, 185, 255, 315  # rows: Asgard, eukaryotes, Archaeplastida, alpha-, cyanobacteria
END = 475
fig.line(25, A, END, A, INK, 2)
fig.path([(75, A), (75, H), (END, H)], INK, 3.5)
fig.path([(350, H), (350, P), (END, P)], INK, 3.5)
fig.line(25, B, END, B, RED, 2, "8 4")
fig.arrow(185, B, 185, H + 12, RED, 2.2, "8 4")
fig.line(25, C, END, C, GREEN, 2, "2 4")
fig.arrow(350, C, 350, P + 12, GREEN, 2.2, "2 4")
for px, py, s in ((75, A, "1"), (185, H, "2"), (270, H, "3"), (350, P, "4")):
    fig.circle(px, py, 11, fill="#ffffff", stroke=INK, width=1.5)
    fig.text(px, py + 5, s, 13, weight="bold")
fig.text(194, 200, "mitochondrion", 13, RED, "start")
fig.text(270, 98, "last common ancestor", 13)
fig.text(359, 225, "plastid", 13, GREEN, "start")
for y, s, c in ((A, "Asgard archaea", INK), (H, "other eukaryotes", INK), (P, "red and green algae,", INK),
                (B, "alphaproteobacteria", RED), (C, "cyanobacteria", GREEN)):
    fig.text(485, y + 5, s, 13, c, "start")
fig.text(485, P + 21, "plants, glaucophytes", 13, INK, "start")
fig.text(25, 24, "thick line: host lineage and eukaryotes", 13, anchor="start")
fig.arrow(25, 345, END, 345, INK, 1.4)
fig.text(250, 366, "time (order of events only, not to scale)", 13)
fig.save(__file__)
