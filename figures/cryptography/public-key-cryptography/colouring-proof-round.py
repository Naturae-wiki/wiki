"""One round of the zero-knowledge proof of 3-colourability on the four-vertex graph of the page: the secret
colouring, the committed permuted colouring, and the edge the verifier has opened. Used in
cryptography/public-key-cryptography/zero-knowledge-proofs."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

edges = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4)]
secret = {1: "R", 2: "G", 3: "B", 4: "R"}
perm = {"R": "B", "G": "R", "B": "G"}
opened = (2, 4)
assert all(secret[a] != secret[b] for a, b in edges)
fill = {"R": PALE["red"], "G": PALE["green"], "B": PALE["blue"]}
pos = {1: (0, 0), 2: (110, 0), 3: (0, 110), 4: (110, 110)}
d = Diagram(800, 290)
for k, (title, note) in enumerate((("1. Known to the prover", "the true colouring"),
                                   ("2. Sent to the verifier", "sealed: colours permuted, then hashed"),
                                   ("3. Verifier asks for edge 2–4", "two different colours: accepted"))):
    x0, y0 = 75 + 270 * k, 95
    d.text(x0 + 55, 30, title, size=15, bold=True)
    d.text(x0 + 55, 262, note, size=13)
    P = {v: (x0 + x, y0 + y) for v, (x, y) in pos.items()}
    for e in edges:
        d.edge(P[e[0]], P[e[1]], r=20, lw=4 if k == 2 and e == opened else 1.5)
    for v, (x, y) in P.items():
        if k == 0:
            d.node(x, y, secret[v], r=20, fill=fill[secret[v]], bold=True)
        elif k == 2 and v in opened:
            c = perm[secret[v]]
            d.node(x, y, c, r=20, fill=fill[c], bold=True, lw=3)
        else:
            d.box(x - 19, y - 19, 38, 38, "?", fill=PALE["grey"], r=5)
        d.text(x + (-33 if v in (1, 3) else 33), y, v, size=13)
d.save(__file__)
