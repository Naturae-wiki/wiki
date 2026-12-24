"""Byte pair encoding on a five-word corpus: state of the words after each merge.
Used by machine-learning/neural-networks/tokenisation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
from collections import Counter

words = {"test": 5, "tests": 3, "rest": 4, "resting": 2, "sing": 3}
seqs = {w: list(w) + ["_"] for w in words}
cols, heads = [dict(seqs)], ["start"]
for _ in range(5):
    pairs = Counter()
    for w, s in seqs.items():
        for p in zip(s, s[1:]):
            pairs[p] += words[w]
    best = max(pairs, key=lambda p: (pairs[p], p))
    new = {}
    for w, s in seqs.items():
        out, i = [], 0
        while i < len(s):
            if tuple(s[i:i + 2]) == best:
                out.append(s[i] + s[i + 1]); i += 2
            else:
                out.append(s[i]); i += 1
        new[w] = out
    seqs = new
    cols.append(dict(seqs)); heads.append(f"{best[0]} + {best[1]}  ({pairs[best]})")
d = Diagram(720, 330)
d.text(20, 24, "merge (count)", size=13, anchor="start", bold=True)
xs = [150, 295, 370, 440, 560, 640]
colw = 13
for r, (h, c) in enumerate(zip(heads, cols)):
    y = 48 + r * 45
    d.text(20, y + 14, h, anchor="start", mono=True, size=13)
    x = 150
    for w in words:
        for t in c[w]:
            wd = 9 * len(t) + 7
            d.box(x, y, wd, 28, t, fill=PALE["blue"] if len(t) > 1 else "#ffffff", mono=True, size=13)
            x += wd
        x = {"test": 262, "tests": 262 + 124, "rest": 262 + 236, "resting": 640, "sing": 0}[w] if False else x + 0
        x = 150 + {"test": 95, "tests": 205, "rest": 300, "resting": 445, "sing": 0}[w]
for w, x in zip(words, (150, 245, 355, 450, 595)):
    d.text(x, 24, f"{w} ×{words[w]}", size=13, anchor="start", bold=True)
d.save(__file__)
print(heads, cols[-1])
