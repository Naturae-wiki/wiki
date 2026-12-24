"""Eleven invented waiting times as a histogram, a dot plot and a box plot on one axis.
Used by probability-and-statistics/statistics/descriptive-statistics."""
import sys
from pathlib import Path
from statistics import mean, quantiles
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

w = [3, 4, 5, 5, 6, 7, 8, 9, 10, 12, 41]
q1, med, q3 = quantiles(w, n=4)
iqr = q3 - q1
inside = [v for v in w if q1 - 1.5 * iqr <= v <= q3 + 1.5 * iqr]
d = Diagram(680, 420)
X = lambda v: 90 + v * 12.4
B, U = 210, 28  # baseline and pixels per person of the histogram
for a in range(0, 45, 5):
    c = sum(a <= v < a + 5 for v in w)
    if c:
        d.box(X(a), B - c * U, 5 * 12.4, c * U, fill=PALE["blue"], stroke=BLUE)
        d.text(X(a + (3.7 if c == 6 else 2.5)), B - c * U / 2, c)
d.line([(X(0), B), (X(45), B)])
for v, name, c, dash, anc, dx in ((med, f"median {med:g}", BLUE, "7 4", "end", -6), (mean(w), f"mean {mean(w):g}", RED, "3 3", "start", 6)):
    d.shapes.append(f'<path d="M{X(v):.1f} 28 L{X(v):.1f} 365" stroke="{c}" stroke-width="2" stroke-dasharray="{dash}"/>')
    d.text(X(v) + dx, 24, name, color=c, anchor=anc)
seen = {}
for v in w:
    k = seen[v] = seen.get(v, 0) + 1
    d.node(X(v), 262 - 13 * (k - 1), r=5, fill=INK)
y = 320
d.line([(X(min(inside)), y), (X(q1), y)]); d.line([(X(q3), y), (X(max(inside)), y)])
for v in (min(inside), max(inside)): d.line([(X(v), y - 9), (X(v), y + 9)])
d.box(X(q1), y - 18, X(q3) - X(q1), 36, fill=PALE["ochre"])
d.shapes.append(f'<path d="M{X(med):.1f} {y - 18} L{X(med):.1f} {y + 18}" stroke="{INK}" stroke-width="3"/>')
for v in w:
    if v not in inside:
        d.node(X(v), y, r=5); d.text(X(v), y - 20, f"beyond {q3 + 1.5 * iqr:g}", size=13)
for yy, s in ((150, "histogram"), (262, "points"), (y, "box plot")): d.text(78, yy, s, anchor="end", size=13)
d.axes(90, 365, 45 * 12.4, 0, [(v / 45, v) for v in range(0, 46, 5)], [], "waiting time (minutes)")
d.save(__file__)
