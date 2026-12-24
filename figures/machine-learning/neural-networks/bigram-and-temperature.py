"""Left: the bigram model counted from the five sentences of the page, as a graph whose paths are sentences.
Right: softmax of the scores 2, 1, 0 at three temperatures. Used in machine-learning/neural-networks/language-models."""
import math
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, INK, OCHRE, PALE

corpus = ["the cat sleeps", "the cat eats", "the dog sleeps", "the dog barks", "a cat eats"]
pairs = Counter()
for s in corpus:
    w = ["start"] + s.split() + ["end"]
    pairs.update(zip(w, w[1:]))
total = Counter()
for (x, _), n in pairs.items():
    total[x] += n

d = Diagram(840, 380)
d.text(20, 22, "The bigram model", size=15, bold=True, anchor="start")
pos = {"start": (45, 190), "the": (150, 120), "a": (150, 270), "cat": (265, 270), "dog": (265, 120),
       "barks": (385, 80), "sleeps": (385, 190), "eats": (385, 300), "end": (490, 190)}
bold = {("start", "the"), ("the", "cat"), ("cat", "sleeps"), ("sleeps", "end")}
for (x, y), n in pairs.items():
    p = Fraction(n, total[x])
    d.edge(pos[x], pos[y], str(p), r=28, arrow=True, lw=3 if (x, y) in bold else 1.4, size=14,
           color=BLUE if (x, y) in bold else INK)
for w, (x, y) in pos.items():
    d.node(x, y, w, r=28, fill=PALE["grey"] if w in ("start", "end") else "#ffffff")
d.text(265, 355, "thick: “the cat sleeps”, 4/5 × 1/2 × 1/3 × 1 = 2/15", size=14)

d.text(570, 22, "Scores 2, 1, 0 at three temperatures", size=15, bold=True, anchor="start")
ax = d.axes(600, 310, 220, 240, [], [(v / 5, f"{v / 5:.1f}") for v in range(6)], "", "probability")
for g, T in enumerate((0.5, 1, 2)):
    e = [math.exp(z / T) for z in (2, 1, 0)]
    for k, v in enumerate(e):
        p = v / sum(e)
        x, y = ax(0.04 + g * 0.33 + k * 0.095, p)
        d.box(x, y, 20, 310 - y, fill=[OCHRE, "#d9b77e", PALE["ochre"]][k], lw=1)
        d.text(x + 10, y - 9, f"{p:.2f}"[1:], size=12)
        d.text(x + 10, 322, 2 - k, size=12)
        print(T, round(p, 3))
    d.text(ax(0.04 + g * 0.33 + 0.14, 0)[0], 343, f"τ = {T}", size=14)
d.save(__file__)
