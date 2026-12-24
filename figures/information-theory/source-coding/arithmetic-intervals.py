"""Successive intervals of the arithmetic coder for the message abac with probabilities 0.6, 0.3, 0.1.
Each bar is the current interval stretched to full width. Exact fractions are used.
Used by information-theory/source-coding/arithmetic-coding."""
import sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, INK, PALE

S = [("a", F(0), F(6, 10)), ("b", F(6, 10), F(3, 10)), ("c", F(9, 10), F(1, 10))]
d = Diagram(740, 470)
X, W, H, STEP = 100, 560, 32, 92
low, w = F(0), F(1)
message = "abac"
fmt = lambda v: f"{float(v):.4f}".rstrip("0").rstrip(".")
for i in range(len(message) + 1):
    y = 24 + STEP * i
    d.text(X - 16, y + H / 2, "start" if i == 0 else "after " + message[:i], size=13, anchor="end")
    d.text(X, y + H + 13, fmt(low), size=13)
    d.text(X + W, y + H + 13, fmt(low + w), size=13)
    if i == len(message):
        d.box(X, y, W, H, fill="#ffffff", lw=2)
        for a in (118, 119):
            u = (F(a, 256) - low) / w
            d.line([(X + W * float(u), y + H), (X + W * float(u), y + H + 7)], lw=2)
            d.text(X + W * float(u), y + H + 16, f"{a}/256", size=13)
        a, b = [(F(k, 256) - low) / w for k in (118, 119)]
        d.box(X + W * float(a), y, W * float(b - a), H, "01110110...", fill=PALE["green"], size=13, bold=True)
        break
    for s, c, p in S:
        on = s == message[i]
        x0, x1 = X + W * float(c), X + W * float(c + p)
        d.box(x0, y, x1 - x0, H, s, fill=PALE["ochre"] if on else "#ffffff", bold=on, lw=2 if on else 1.2)
        if on:
            for p0, p1 in ((x0, X), (x1, X + W)):
                if abs(p0 - p1) > 1:
                    d.line([(p0, y + H), (p1, y + STEP)], color=GREY, dash="4 4", lw=1.2)
            new = (low + w * c, w * p)
    low, w = new
d.save(__file__)
