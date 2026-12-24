"""Outcomes per 100 people in two groups with base rates 50% and 20% under two classifiers.
Used by machine-learning/learning-foundations/fairness-and-interpretability."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
d = Diagram(700, 330)
rows = [("Equal precision", "A", 50, 10), ("", "B", 20, 4), ("Equal error rates", "A", 50, 10), ("", "B", 20, 16)]
ys = [62, 107, 192, 237]
for (title, g, pos, fp), y in zip(rows, ys):
    tp = round(.8 * pos)
    if title:
        d.text(20, y - 20, title, bold=True, anchor="start")
    d.text(38, y + 16, f"group {g}", anchor="start", size=13)
    x = 105
    for name, n, col in [("TP", tp, PALE["green"]), ("FP", fp, PALE["red"]),
                         ("FN", pos - tp, PALE["ochre"]), ("TN", 100 - pos - fp, PALE["grey"])]:
        d.box(x, y, n * 4, 32, f"{name} {n}" if n >= 10 else str(n), fill=col, size=12)
        x += n * 4
    d.text(515, y + 9, f"precision {tp}/{tp + fp} = {tp / (tp + fp):.2f}", size=12, anchor="start")
    d.text(515, y + 25, f"FPR {fp}/{100 - pos} = {fp / (100 - pos):.2f}", size=12, anchor="start")
d.text(20, 300, "Order in each bar: TP, FP (both selected), then FN, TN (both refused). TPR is 0.80 in every row.",
       size=13, anchor="start")
d.save(__file__)
