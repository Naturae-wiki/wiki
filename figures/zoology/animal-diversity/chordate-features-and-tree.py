"""Top: side view of a generalised chordate with the five shared features.
Bottom: tree of the living chordates with the features each group keeps in the larva or embryo (L) and adult (A).

Used by content/zoology/animal-diversity/chordates.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 510, font=13)
# --- body, head to the left; half height of the body along x
X0, X1, Y = 60, 610, 120


def half(t):
    if t < 0.5:
        return 48 * min(1, (t + 0.02) / 0.15) ** 0.5
    return 48 - 18 * (t - 0.5) / 0.42 if t < 0.92 else 30 * ((1 - t) / 0.08) ** 0.5


ts = [i / 40 for i in range(41)]
top = [(X0 + t * (X1 - X0), Y - half(t)) for t in ts]
bottom = [(X0 + t * (X1 - X0), Y + half(t)) for t in reversed(ts)]
fig.path(top + bottom, INK, 1.6, fill="#F1E9DA", close=True)
# nerve cord (hollow: two lines) and notochord
fig.rect(100, 91, 456, 8, stroke=BLUE, width=1.6, rx=4, fill="#ffffff")
fig.rect(94, 105, 474, 13, stroke=RED, width=1.6, rx=6, fill="#E3BFB6")
# gut with mouth and anus
fig.path([(64, 128), (90, 126), (215, 126), (250, 131), (420, 129), (430, 164)], INK, 1.4)
fig.path([(66, 142), (90, 152), (215, 152), (250, 143), (406, 141), (416, 165)], INK, 1.4)
for k in range(6):
    fig.line(112 + 17 * k, 130, 106 + 17 * k, 147, GREEN, 3)
fig.line(112, 155, 208, 155, OCHRE, 4)
# labels with leader lines
fig.text(300, 24, "dorsal hollow nerve cord", color=BLUE)
fig.line(300, 29, 300, 90, BLUE, 1)
fig.text(470, 46, "notochord", color=RED)
fig.line(470, 51, 470, 104, RED, 1)
fig.text(545, 190, "post-anal tail")
fig.line(545, 177, 545, 140, INK, 1)
fig.text(420, 192, "anus")
fig.line(421, 179, 423, 168, INK, 1)
fig.text(290, 192, "gut")
fig.line(290, 179, 290, 145, INK, 1)
fig.text(168, 208, "endostyle", color=OCHRE)
fig.line(168, 194, 168, 159, OCHRE, 1)
fig.text(78, 192, "pharyngeal slits", color=GREEN)
fig.line(100, 179, 107, 149, GREEN, 1)
fig.text(28, 139, "mouth")

# --- tree and matrix
cols = [("notochord", 330), ("nerve cord", 408), ("slits", 474), ("endostyle", 540), ("tail", 608)]
rows = [("lancelets", 296, ["L A"] * 5),
        ("tunicates", 346, ["L", "L", "L A", "L A", "L"]),
        ("vertebrates", 396, ["L (A)", "L A", "L (A)", "L*", "L (A)"])]
for name, x in cols:
    fig.text(x, 258, name, weight="bold")
fig.line(190, 268, 645, 268, INK, 1)
for name, y, vals in rows:
    fig.text(198, y + 5, name, anchor="start", weight="bold")
    for (c, x), v in zip(cols, vals):
        fig.text(x, y + 5, v)
fig.path([(190, 296), (50, 296), (50, 371), (120, 371)], INK, 2)
fig.path([(190, 346), (120, 346), (120, 396), (190, 396)], INK, 2)
fig.line(25, 333, 50, 333, INK, 2)
fig.circle(120, 371, 4, fill=INK)
fig.text(112, 391, "Olfactores", anchor="end")
fig.text(20, 440, "L: in the larva or embryo.  A: in the adult.  (A): in some groups, or only as a remnant.", anchor="start")
fig.text(20, 462, "* In larval lampreys an endostyle; in adults and in other vertebrates a thyroid gland.", anchor="start")
fig.text(20, 484, "Tunicates: the common sessile kind; larvaceans keep the tail and notochord as adults.", anchor="start")
fig.save(__file__)
