"""LZ77 tokens and LZ78 trie of the string 'banana bandana', both computed by running the greedy parsers.
Used by information-theory/source-coding/dictionary-compression."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

S = "banana bandana"


def lz77(s, shortest=3):
    out, i = [], 0
    while i < len(s):
        best = (0, 0)
        for d in range(1, i + 1):
            n = 0
            while i + n < len(s) and s[i + n] == s[i + n - d]:
                n += 1
            if n > best[0]:
                best = (n, d)
        n, d = best if best[0] >= shortest else (1, 0)
        out.append((i, n, d))
        i += n
    return out


def lz78(s):
    index, out, w = {"": 0}, [], ""
    for c in s:
        if w + c in index:
            w += c
        else:
            index[w + c] = len(index)
            out.append((index[w], c, w + c))
            w = ""
    return index, out


show = lambda c: "␣" if c == " " else c
d = Diagram(720, 576)
W, X0, Y = 44, 52, 130
d.text(X0, 24, "(a) LZ77: 5 literals and 3 references", bold=True, anchor="start")
for k, c in enumerate(S):
    d.text(X0 + (k + .5) * W, Y - 14, k, size=12, color=GREY)
refs = 0
for i, n, dist in lz77(S):
    for k in range(i, i + n):
        d.box(X0 + k * W, Y, W, 36, "_" if S[k] == " " else S[k], fill=PALE["blue"] if dist else "#ffffff", size=16)
    mid = X0 + (i + n / 2) * W
    if dist:
        y = Y + 58 + 34 * refs
        refs += 1
        a, b = X0 + (i - dist + .32) * W, X0 + (i + .7) * W
        d.line([(b, Y + 38), (b, y), (a, y), (a, Y + 40)], arrow=True, color=BLUE, lw=1.8)
        d.text(b + 8, y, f"back {dist}, copy {n}", anchor="start", size=13, color=BLUE)
        d.box(X0 + i * W + 2, Y - 58, n * W - 4, 28, f"({dist}, {n})", fill=PALE["blue"], size=13)
    else:
        d.box(mid - W / 2 + 2, Y - 58, W - 4, 28, "_" if S[i] == " " else S[i], size=14)

index, out = lz78(S)
top = 318
d.text(X0, top, "(b) LZ78: each phrase adds one node", bold=True, anchor="start")
pos = {"": (200, top + 40)}
order = {1: ["b", "a", "n"], 2: ["ba", "an", "a ", "nd"], 3: ["ana"]}
assert sorted(sum(order.values(), [])) == sorted(w for w in index if w)
xs = {"b": 80, "a": 200, "n": 320, "ba": 80, "an": 160, "a ": 240, "nd": 320, "ana": 160}
for lev, ws in order.items():
    for w in ws:
        pos[w] = (xs[w], top + 40 + 62 * lev)
for w, p in pos.items():
    d.node(*p, index[w], r=16, fill=PALE["ochre"] if w else "#ffffff", size=14)
    if w:
        d.edge(pos[w[:-1]], p, "_" if w[-1] == " " else w[-1], r=16, size=15, gap=11)
d.text(430, top + 28, "node", size=13, bold=True); d.text(510, top + 28, "output", size=13, bold=True)
d.text(610, top + 28, "phrase", size=13, bold=True)
for k, (ref, c, w) in enumerate(out, 1):
    y = top + 28 + 24 * k
    d.text(430, y, k); d.text(510, y, f"({ref}, {c.replace(' ', '_')})"); d.text(610, y, w.replace(" ", "_"), mono=True)
d.save(__file__)
