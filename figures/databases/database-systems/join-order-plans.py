"""Two join trees for the four-table example, with estimated rows computed at each node.
Used by databases/database-systems/query-optimisation."""
import sys
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

ROWS = {"S": 200, "E": 50_000, "C": 20, "T": 40}
NAME = {"S": "student\none city", "E": "exam", "C": "course\none dept.", "T": "teacher"}
KEEP = {"ES": Fraction(1, 10_000), "CE": Fraction(1, 200), "CT": Fraction(1, 40)}


def size(tables):
    n = Fraction(1)
    for t in tables:
        n *= ROWS[t]
    for pair, f in KEEP.items():
        if set(pair) <= set(tables):
            n *= f
    return int(n)


d = Diagram(800, 430)
BW, BH = 78, 44


def draw(tree, places):
    """tree: letter or pair; places maps the set of tables to a position. Returns tables and cost."""
    if isinstance(tree, str):
        x, y = places[tree]
        d.box(x - BW / 2, y - BH / 2, BW, BH, NAME[tree], fill=PALE["grey"], size=13)
        return tree, 0
    parts = [draw(t, places) for t in tree]
    tables = "".join(sorted("".join(p[0] for p in parts)))
    x, y = places[tables]
    for t, _ in parts:
        cx, cy = places[t]
        n = size(t)
        big = len(t) > 1 and n >= 5000
        x0, y0 = cx, cy - (16 if len(t) > 1 else BH / 2)
        x1, y1 = x + (cx > x) * 20 - (cx < x) * 20, y + 16
        d.line([(x0, y0), (x1, y1)],
               color=RED if big else INK, lw=4 if big else 1.6, arrow=True)
        left = cx < x
        d.text((x0 + x1) / 2 + (-13 if left else 13), (y0 + y1) / 2 - 7, f"{n:,}", anchor="end" if left else "start",
               size=14, bold=len(t) > 1, color=RED if big else INK)
    d.box(x - 30, y - 16, 60, 32, "join", fill=PALE["blue"], r=8, size=14)
    return tables, sum(c for _, c in parts) + size(tables)


for tree, places, x, title in [
        ((("C", "T"), ("S", "E")), {"C": (55, 340), "T": (150, 340), "S": (245, 340), "E": (340, 340),
                                    "CT": (102, 210), "ES": (292, 210), "CEST": (197, 90)}, 197, "cheapest plan"),
        (((("C", "T"), "E"), "S"), {"C": (455, 340), "T": (550, 340), "CT": (502, 250), "E": (650, 250),
                                    "CET": (577, 165), "S": (745, 165), "CEST": (662, 90)}, 640, "a worse plan")]:
    tables, cost = draw(tree, places)
    rx, ry = places[tables]
    d.line([(rx, ry - 16), (rx, ry - 44)], arrow=True)
    d.text(rx + 10, ry - 34, f"{size(tables):,} rows", anchor="start", size=14, bold=True)
    d.text(x, 20, title, bold=True, size=15)
    d.text(x, 400, f"rows produced by joins: {cost:,}", size=14, bold=True)
d.line([(400, 10), (400, 415)], color="#8a837c", lw=1, dash="4 4")
d.save(__file__)
