"""Centre vectors of the skip-gram model trained on the 12 sentences of the page, with the same code and seed.
Used by machine-learning/neural-networks/word-embeddings."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import numpy as np

text = """cat eats fish. cat eats meat. cat drinks milk. dog eats meat. dog drinks milk. dog drinks water.
king rules land. king rules city. king wears crown. queen rules city. queen wears crown. queen wears robe"""
sents = [s.split() for s in text.split(".")]
vocab = sorted({w for s in sents for w in s})
C = np.zeros((len(vocab), len(vocab)))
for s in sents:
    for a in s:
        for b in s:
            if a != b:
                C[vocab.index(a), vocab.index(b)] += 1
rng = np.random.default_rng(1)
V = rng.normal(0, 0.1, (len(vocab), 2))
U = rng.normal(0, 0.1, (len(vocab), 2))
for _ in range(300):
    P = np.exp(V @ U.T)
    P /= P.sum(axis=1, keepdims=True)
    G = C - C.sum(axis=1, keepdims=True) * P
    V, U = V + 0.02 * G @ U, U + 0.02 * G.T @ V
if __name__ == "__main__":
    print({w: v.round(2).tolist() for w, v in zip(vocab, V)})
    animals = {"cat", "dog", "eats", "drinks", "fish", "meat", "milk", "water"}
    m = np.abs(V).max()
    d = Diagram(640, 440)
    cx, cy, S = 320, 210, 180 / m
    d.line([(20, cy), (620, cy)], color=GREY, lw=1)
    d.line([(cx, 15), (cx, 405)], color=GREY, lw=1)
    for w, (a, b) in zip(vocab, V):
        x, y = cx + S * a, cy - S * b
        if w in animals:
            d.node(x, y, r=5, fill=PALE["blue"], stroke=BLUE, lw=2)
        else:
            d.box(x - 5, y - 5, 10, 10, fill=PALE["red"], stroke=RED, lw=2)
        if w in ("cat", "dog", "king"):
            d.text(x - 10, y + (6 if w == "dog" else -4), w, anchor="end")
        else:
            d.text(x + 10, y - (12 if w == "rules" else 0), w, anchor="start")
    d.save(__file__)
