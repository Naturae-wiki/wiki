"""Left: external calibration line and the reading of an unknown. Right: standard addition on the same
sample, whose matrix lowers the slope. Illustrative data, lines fitted by least squares.
Used by content/analytical-chemistry/quantitative-analysis/calibration-and-standards.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE


def fit(x, y):
    n, xb, yb = len(x), sum(x) / len(x), sum(y) / len(y)
    b = sum((u - xb) * (v - yb) for u, v in zip(x, y)) / sum((u - xb) ** 2 for u in x)
    return yb - b * xb, b


C, S = [0, 2, 4, 6, 8, 10], [0.005, 0.102, 0.206, 0.303, 0.407, 0.502]
CA, SA = [0, 2, 4, 6, 8], [0.161, 0.239, 0.322, 0.399, 0.481]
S0 = 0.164

fig = Svg(660, 340)
Y = lambda s: 270 - 400 * s


def axes(x0, x1, yax, ticks, X, title, xlabel):
    fig.line(x0, Y(0), x1, Y(0))
    fig.line(yax, Y(0), yax, Y(0.55))
    for t in ticks:
        fig.line(X(t), Y(0), X(t), Y(0) + 5)
        fig.text(X(t), Y(0) + 20, str(t).replace("-", "−"), 13)
    fig.text((x0 + x1) / 2, 24, title, 15, weight="bold")
    fig.text((x0 + x1) / 2, 318, xlabel, 13)


# left panel
X = lambda c: 60 + 23 * c
axes(60, 302, 60, C, X, "External calibration", "concentration of standard / (mg/L)")
for t in (0.1, 0.2, 0.3, 0.4, 0.5):
    fig.line(55, Y(t), 60, Y(t))
    fig.text(51, Y(t) + 4.5, f"{t:.1f}", 13, anchor="end")
fig.text(16, 160, "signal")
fig.parts[-1] = fig.parts[-1].replace("<text ", '<text transform="rotate(-90 16 160)" ')
a, b = fit(C, S)
fig.line(X(0), Y(a), X(10.3), Y(a + b * 10.3), BLUE, 2)
for c, s in zip(C, S):
    fig.circle(X(c), Y(s), 4, fill=BLUE, stroke=BLUE)
x0 = (S0 - a) / b
fig.line(60, Y(S0), X(x0), Y(S0), RED, 1.6, "5 4")
fig.arrow(X(x0), Y(S0), X(x0), Y(0) - 1, RED, 1.6, "5 4")
fig.text(X(x0) + 9, Y(0.045), f"sample reads {x0:.2f}", 13, RED, "start")
fig.text(X(4.3), Y(0.40), "slope 0.0500", 13, BLUE, "end")

# right panel: both lines, blank-corrected signal
X = lambda c: 450 + 19.5 * c
axes(355, 632, 450, [-4, -2, 0, 2, 4, 6, 8], X, "Standard addition", "added concentration / (mg/L)")
a2, b2 = fit(CA, SA)
fig.line(X(-a2 / b2), Y(0), X(0), Y(a2), OCHRE, 2, "6 4")
fig.line(X(0), Y(a2), X(8.5), Y(a2 + b2 * 8.5), OCHRE, 2)
for c, s in zip(CA, SA):
    fig.rect(X(c) - 4, Y(s) - 4, 8, 8, fill=OCHRE, stroke=OCHRE)
fig.circle(X(-a2 / b2), Y(0), 5, stroke=RED, width=2)
fig.text(X(-a2 / b2) - 7, Y(0.045), f"−{a2 / b2:.2f}", 13, RED)
fig.text(X(3), Y(0.42), "slope 0.0400", 13, OCHRE)
fig.text(X(4), Y(0.13), "unspiked sample", 13, INK)
fig.arrow(X(1.0), Y(0.142), X(0) + 7, Y(0.158), INK, 1.3)
fig.save(__file__)
