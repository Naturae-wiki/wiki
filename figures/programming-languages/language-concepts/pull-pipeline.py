"""Requests and values in the generator pipeline even(squares(naturals())) up to the first result,
recorded while real generators run. Used by the page Coroutines and generators."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

events = []  # (from column, to column, label)


def ask(gen, me, src):
    events.append((me, src, "next"))
    v = next(gen)
    events.append((src, me, f"yield {v}"))
    return v


def naturals():
    n = 1
    while True:
        yield n
        n += 1


def squares(source):
    while True:
        yield ask(source, 1, 0) ** 2


def even(source):
    while True:
        x = ask(source, 2, 1)
        if x % 2 == 0:
            yield x


ask(even(squares(naturals())), 3, 2)
step = 34
d = Diagram(720, 110 + step * len(events))
X = [90, 270, 450, 630]
bottom = 80 + step * len(events)
for x, s in zip(X, ("naturals", "squares", "even", "caller")):
    d.line([(x, 46), (x, bottom)], color=GREY, dash="4 4", lw=1)
    d.box(x - 50, 16, 100, 30, s, fill=PALE["blue"], size=14, mono=True)
for i, (a, b, s) in enumerate(events):
    y = 80 + step * i
    req = s == "next"
    d.line([(X[a], y), (X[b] + (4 if b < a else -4), y)], arrow=True, color=BLUE if req else RED, dash="6 3" if req else None)
    d.text((X[a] + X[b]) / 2, y - 10, s, size=13, color=BLUE if req else RED)
    if s == "yield 1" and b == 2:
        d.text(X[2] + 12, y, "1 is odd: ask again", size=13, anchor="start")
d.text(360, bottom + 16, "dashed arrow: request; solid arrow: value returned at a yield", size=13, color=GREY)
d.save(__file__)
