"""Reciprocal crosses for an X-linked recessive allele (white eyes in Drosophila), followed to the F2.
The offspring of each cross are computed from the gametes of the parents.

Used by content/genetics/classical-genetics/sex-chromosomes-and-sex-linkage.md
"""
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, BLUE

TAN, GREY = "#e3c48f", "#8a8178"
fig = Svg(660, 400)


def fly(cx, y, sex, chroms, note=""):
    """Two sex chromosomes, with sex, eye colour and an optional share below."""
    for k, c in enumerate(chroms):
        x = cx - 21 + 23 * k
        if c == "Y":
            fig.rect(x, y, 19, 24, "#fff", GREY, 1.4, 6)
            fig.text(x + 9.5, y + 17, "Y", 13, GREY)
        else:
            fig.rect(x, y, 19, 44, TAN if c == "+" else "#fff", INK, 1.4, 6)
            fig.text(x + 9.5, y + 27, c, 15, weight="bold")
    fig.text(cx, y + 61, sex, 13)
    white = "+" not in chroms
    fig.text(cx, y + 77, "white" if white else "red", 13, BLUE if white else INK, weight="bold" if white else None)
    if note:
        fig.text(cx, y + 94, note, 13)


def cross(mother, father):
    kids = [tuple(sorted(k, key="+wY".index)) for k in product(mother, father)]
    females = [k for k in kids if "Y" not in k]
    males = [k for k in kids if "Y" in k]
    return females, males


for x0, title, mother, father in ((0, "(a) Red mother, white father", "++", "wY"),
                                  (330, "(b) White mother, red father", "ww", "+Y")):
    cx = x0 + 175
    fig.text(cx, 22, title, 14, weight="bold")
    rows = (42, 156, 272)
    for y, lab in zip(rows, ("P", "F_1", "F_2")):
        fig.text(x0 + 20, y + 27, lab, 15, weight="bold")
    females, males = cross(mother, father)
    assert len(set(females)) == len(set(males)) == 1
    for y, f, m in ((rows[0], mother, father), (rows[1], females[0], males[0])):
        fly(cx - 60, y, "female", f)
        fly(cx + 60, y, "male", m)
        fig.text(cx, y + 28, "×", 20)
        fig.arrow(cx, y + 52, cx, y + 104)
    f2 = sum(cross(females[0], males[0]), [])
    for k, ind in enumerate(f2):
        fly(cx - 111 + 74 * k, rows[2], "male" if "Y" in ind else "female", ind, "1/4")
    n = sum("+" not in i for i in f2)
    nm = sum("+" not in i for i in f2 if "Y" in i)
    fig.text(cx, 392, f"white: {nm} of 2 male, {n - nm} of 2 female classes", 13)
fig.line(334, 14, 334, 392, GREY, 1, "4 4")
fig.save(__file__)
