"""Densities of a noisy count for two neighbouring data sets (true counts 40 and 41), epsilon = 0.5.
Used by content/cryptography/system-security/differential-privacy.md"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE

eps, b = 0.5, 2.0
f = lambda x, c: math.exp(-abs(x - c) / b) / (2 * b)
d = Diagram(700, 370)
X = lambda v: 70 + (v - 30) * 28
Y = lambda p: 310 - p * 960
d.line([(X(30), 310), (X(51), 310)]); d.line([(70, 310), (70, 50)])
for v in range(30, 52, 5):
    d.line([(X(v), 310), (X(v), 316)]); d.text(X(v), 328, v, size=12)
for p in (0, .05, .1, .15, .2, .25):
    d.line([(64, Y(p)), (70, Y(p))]); d.text(58, Y(p), f"{p:.2f}", size=12, anchor="end")
d.text(364, 352, "published value", size=13); d.text(20, 28, "probability density", size=13, anchor="start")
for c, col, dash in ((40, BLUE, None), (41, RED, "7 4")):
    d.line([(X(30 + k / 10), Y(f(30 + k / 10, c))) for k in range(211)], color=col, lw=2.5, dash=dash)
d.text(X(39) - 10, Y(.225), "true count 40 (solid)", size=13, color=BLUE, anchor="end")
d.text(X(42) + 14, Y(.225), "true count 41 (dashed)", size=13, color=RED, anchor="start")
d.line([(X(44), 310), (X(44), Y(f(44, 41)))], lw=1.2, color=INK)
d.node(X(44), Y(f(44, 40)), r=4, fill=BLUE); d.node(X(44), Y(f(44, 41)), r=4, fill=RED)
d.text(X(44) + 22, Y(.105), f"at 44: {f(44,41):.4f} / {f(44,40):.4f} = {f(44,41)/f(44,40):.2f}", size=13, anchor="start")
d.save(__file__)
