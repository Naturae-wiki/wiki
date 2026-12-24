"""Inverted index with positions for four short documents, and the intersection for cat AND dog, computed.
Used by databases/database-systems/full-text-search."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

DOCS = ["the cat sat on the mat", "the dog chased the cat", "the dog sat", "a cat and a dog and a mouse"]
index = {}
for n, t in enumerate(DOCS, 1):
    for i, w in enumerate(t.split(), 1):
        index.setdefault(w, {}).setdefault(n, []).append(i)
both = sorted(set(index["cat"]) & set(index["dog"]))
d = Diagram(780, 330)
d.text(130, 24, "documents", bold=True)
for n, t in enumerate(DOCS, 1):
    d.box(14, 48 + 52 * (n - 1), 240, 38, f"{n}  {t}", size=14, fill=PALE["grey"])
d.line([(262, 145), (308, 145)], arrow=True)
d.text(365, 24, "dictionary", bold=True)
d.text(590, 24, "postings, document: positions", bold=True)
for r, w in enumerate(["cat", "dog", "mat", "sat", "the"]):
    y = 48 + 42 * r
    d.box(320, y, 90, 32, w, fill=PALE["blue"])
    d.line([(410, y + 16), (446, y + 16)], arrow=True)
    for j, (n, p) in enumerate(index[w].items()):
        on = w in ("cat", "dog") and n in both
        d.box(450 + 90 * j, y, 80, 32, f"{n}: " + ", ".join(map(str, p)), fill=PALE["green"] if on else "#ffffff", bold=on)
d.text(390, 300, "cat AND dog: documents " + " and ".join(map(str, both)), size=15, bold=True)
d.save(__file__)
