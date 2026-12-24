"""Organ identities computed from the rules of the ABC model for the wild type and for the loss
of A, B or C function in a four-whorled flower. Used by botany/plant-structure/flowers."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

ORGAN = {"A": "sepal", "AB": "petal", "BC": "stamen", "C": "carpel", "": "leaf-like"}


def activity(whorl, lost=""):
    """Functions active in a whorl (1 to 4). A and C exclude each other."""
    a = whorl <= 2 and "A" not in lost
    c = whorl >= 3 and "C" not in lost
    if "A" in lost and "C" not in lost:
        c = True      # C spreads into whorls 1 and 2
    if "C" in lost and "A" not in lost:
        a = True      # A spreads into whorls 3 and 4
    b = whorl in (2, 3) and "B" not in lost
    return ("A" if a else "") + ("B" if b else "") + ("C" if c else "")


fig = Svg(660, 410, font=14)
CW, H = 66, 34
STYLE = {"A": (GREEN, "#e3ecd8"), "B": (OCHRE, "#f5e6cc"), "C": (BLUE, "#d9e5ee")}
panels = [("Wild type", ""), ("A function lost", "A"), ("B function lost", "B"), ("C function lost", "C")]
wild = [ORGAN[activity(w)] for w in range(1, 5)]
for k, (title, lost) in enumerate(panels):
    x0, y0 = 44 + 322 * (k % 2), 30 + 190 * (k // 2)
    fig.text(x0 + 2 * CW, y0, title, 15, weight="bold")
    fig.text(x0 - 6, y0 + 28, "whorl", 13, anchor="end")
    act = [activity(w, lost) for w in range(1, 5)]
    for w in range(4):
        fig.text(x0 + (w + 0.5) * CW, y0 + 28, str(w + 1), 13)
        organ = ORGAN[act[w]]
        changed = organ != wild[w]
        yo = y0 + 140
        if changed:
            fig.rect(x0 + w * CW + 3, yo - 17, CW - 6, 25, stroke=RED, width=2, rx=4)
        fig.text(x0 + (w + 0.5) * CW, yo, organ, 14, RED if changed else INK, weight="bold" if changed else None)
    for f, row in (("B", 0), ("A", 1), ("C", 1)):
        ws = [w for w in range(4) if f in act[w]]
        if ws:
            col, fill = STYLE[f]
            xa, wd = x0 + ws[0] * CW, len(ws) * CW
            fig.rect(xa + 1, y0 + 38 + row * (H + 4), wd - 2, H, fill, col, 1.8)
            fig.text(xa + wd / 2, y0 + 38 + row * (H + 4) + 23, f, 16, col, weight="bold")
fig.text(330, 398, "Red frame: organ differs from the wild type", 13, RED)
fig.save(__file__)
