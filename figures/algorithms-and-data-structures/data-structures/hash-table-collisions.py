"""The keys 15, 22, 40, 8, 33 stored in a table of 7 slots with h(k) = k mod 7, once with chaining
and once with linear probing. Used by algorithms-and-data-structures/data-structures/hash-tables."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREY, PALE

KEYS, M = [15, 22, 40, 8, 33], 7
chains = [[] for _ in range(M)]
table, probes = [None] * M, {}
for k in KEYS:
    chains[k % M].append(k)
    i, seen = k % M, []
    while table[i] is not None:
        seen.append(i)
        i = (i + 1) % M
    table[i], probes[k] = k, seen + [i]

d = Diagram(700, 350)
Y0, H = 62, 38
d.text(20, 22, "(a) Chaining", size=15, anchor="start", bold=True)
d.text(390, 22, "(b) Linear probing", size=15, anchor="start", bold=True)
d.text(545, 46, "slots examined on insertion", size=13, color=GREY)
for i in range(M):
    y = Y0 + i * H
    d.text(30, y + H / 2, i, color=GREY)
    d.box(44, y, 40, H, fill=PALE["grey"] if not chains[i] else "#ffffff")
    x = 64
    for k in chains[i]:
        d.line([(x, y + H / 2), (x + 46 if x == 64 else x + 40, y + H / 2)], arrow=True)
        x = x + 46 if x == 64 else x + 40
        d.box(x, y + 6, 44, H - 12, k, fill=PALE["blue"])
        x += 44
    d.text(400, y + H / 2, i, color=GREY)
    k = table[i]
    moved = k is not None and k % M != i
    d.box(414, y, 50, H, "" if k is None else k,
          fill=PALE["grey"] if k is None else PALE["red"] if moved else PALE["blue"], bold=moved)
    if k is not None:
        d.text(480, y + H / 2, ", ".join(map(str, probes[k])) + ("  (displaced)" if moved else ""),
               anchor="start", color=RED if moved else INK)
d.save(__file__)
