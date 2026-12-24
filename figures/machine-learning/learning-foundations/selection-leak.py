"""Cross-validated accuracy on pure noise when features are selected before or inside the folds.
Used by machine-learning/learning-foundations/feature-engineering."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import random


def accuracy(seed, leak, n=40, p=1000, k=10):
    rng = random.Random(seed)
    y = [1] * (n // 2) + [-1] * (n // 2)
    X = [[rng.gauss(0, 1) for _ in range(p)] for _ in range(n)]
    order = list(range(n))
    rng.shuffle(order)

    def select(rows):
        return sorted(range(p), key=lambda j: -abs(sum(X[i][j] * y[i] for i in rows)))[:k]

    everything, hits = select(order), 0
    for fold in range(5):
        test = order[fold::5]
        train = [i for i in order if i not in test]
        chosen = everything if leak else select(train)
        mean = {c: [sum(X[i][j] for i in train if y[i] == c) / sum(y[i] == c for i in train)
                    for j in chosen] for c in (1, -1)}
        for i in test:
            dist = {c: sum((X[i][j] - m) ** 2 for j, m in zip(chosen, mean[c])) for c in mean}
            hits += min(dist, key=dist.get) == y[i]
    return hits / n


d = Diagram(660, 250)
at = d.axes(190, 180, 430, 130, [(t / 10, f"{t / 10:.1f}") for t in range(0, 11, 2)], [],
            "cross-validated accuracy on random labels")
d.line([at(0.5, 0), at(0.5, 1)], color=GREY, dash="5 4")
d.text(at(0.5, 0)[0], 34, "coin flip: 0.5", size=13)
for row, (leak, name, col) in enumerate([(True, "selected on all rows", RED), (False, "selected inside folds", BLUE)]):
    seen, v = {}, 0.72 - 0.45 * row
    scores = [accuracy(s, leak) for s in range(20)]
    for a in scores:
        seen[a] = seen.get(a, 0) + 1
        px, py = at(a, v)
        d.node(px, py - 9 * (seen[a] - 1) + 8, r=4, fill=col if leak else "#ffffff", stroke=col)
    d.text(178, at(0, v)[1], name, size=13, anchor="end")
    d.text(178, at(0, v)[1] + 17, f"mean {sum(scores) / 20:.3f}", size=12, anchor="end")
d.save(__file__)
