"""Prior and posterior probabilities of three machines after 0, 1 and 2 faulty parts.
Used by probability-and-statistics/probability/bayes-theorem."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

p, like = [0.5, 0.3, 0.2], [0.01, 0.02, 0.05]
d = Diagram(640, 310)
W, H, X, Y = 540, 220, 70, 250
d.axes(X, Y, W, H, [], [(v / 0.8, f"{v:.1f}") for v in (0, 0.2, 0.4, 0.6, 0.8)])
d.text(X, 14, "probability", size=13)
for g, title in enumerate(("prior", "after one faulty part", "after two faulty parts")):
    for i, m in enumerate("ABC"):
        h = p[i] / 0.8 * H
        x = X + 22 + g * 178 + i * 46
        d.box(x, Y - h, 40, h, fill=PALE[("blue", "ochre", "red")[i]])
        d.text(x + 20, Y - h - 10, f"{p[i]:.3f}", size=12)
        d.text(x + 20, Y + 14, m, size=13)
    d.text(X + 22 + g * 178 + 66, Y + 38, title, size=13, bold=True)
    w = [a * b for a, b in zip(p, like)]
    p = [a / sum(w) for a in w]
d.save(__file__)
