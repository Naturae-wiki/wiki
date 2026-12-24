"""Dilution at constant amount of solute: rectangles of sides V and c with the same area n = cV,
and the hyperbola c = n/V through their corners.

Used in content/general-chemistry/chemical-reactions/concentration-and-dilution.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

N = 0.60 * 40  # mmol: 40 mL at 0.60 mol/L
STEPS = [(40, RED, None), (80, BLUE, "9 5"), (200, GREEN, "3 4")]

fig = Svg(660, 380)
X = lambda v: 80 + v * 2.3
Y = lambda c: 320 - c * 400

for v, color, dash in STEPS:
    c = N / v
    fig.path([(X(0), Y(c)), (X(v), Y(c)), (X(v), Y(0))], color, 2.4, dash=dash)
fig.path([(X(N / 0.70 + (240 - N / 0.70) * (k / 80) ** 1.6), Y(N / (N / 0.70 + (240 - N / 0.70) * (k / 80) ** 1.6)))
          for k in range(81)], INK, 1.5)
fig.line(X(0), Y(0), X(240), Y(0))
fig.line(X(0), Y(0), X(0), Y(0.72))
for v in range(0, 241, 40):
    fig.line(X(v), Y(0), X(v), Y(0) + 5, width=1.2)
    fig.text(X(v), Y(0) + 20, str(v), 13)
for k in range(0, 8):
    fig.line(X(0) - 5, Y(k / 10), X(0), Y(k / 10), width=1.2)
    fig.text(X(0) - 9, Y(k / 10) + 5, f"{k / 10:.1f}", 13, anchor="end")
for v, color, _ in STEPS:
    c = N / v
    fig.circle(X(v), Y(c), 4.5, fill=color, stroke="none")
    x, y, anchor = (X(v) + 10, Y(c) - 8, "start") if v < 200 else (X(v) + 20, Y(c) - 20, "middle")
    fig.text(x, y, f"{v} mL at {c:.2f} mol/L", 14, color, anchor)
fig.text(X(118), Y(0.55), f"every rectangle has the area cV = {N:.0f} mmol", 14, anchor="start")
fig.text(X(135), Y(N / 125) - 14, "c = n/V", 14, italic=True)
fig.text(X(120), 362, "volume of solution V / mL", 14)
fig.raw(f'<g transform="translate(28 {Y(0.35):.0f}) rotate(-90)">')
fig.text(0, 0, "concentration c / (mol/L)", 14)
fig.raw("</g>")
fig.save(__file__)
