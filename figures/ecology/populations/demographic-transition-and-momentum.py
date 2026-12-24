"""Schematic demographic transition, and population momentum in a female age-class model.

Left: birth and death rates falling as logistic curves (38 to 11 and 36 to 10 per 1000, midpoints 150 and 90).
Right: 5-year classes with an invented survival schedule, births at ages 20-39, stable start at fertility
5 births per woman; at time 0 fertility drops at once to replacement, or to 1.6, or to replacement over 40 years.
Used by content/ecology/populations/human-population-growth.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

birth = lambda t: 11 + 27 / (1 + exp((t - 150) / 12))
death = lambda t: 10 + 26 / (1 + exp((t - 90) / 14))
S = [0.96] + [0.995] * 11 + [0.96, 0.93, 0.88, 0.80, 0.68, 0.5, 0.3]   # survival to the next class
G = 0.488
FERT = range(4, 8)
# newborn class counts births surviving the first step; l at each class
L = [1.0]
for s in S:
    L.append(L[-1] * s)
REPL = 1 / (G * sum(L[i] for i in FERT) / 4)


def step(n, tfr):
    m = [n[0] * 0] + [n[i] * S[i] for i in range(len(S))]
    m[0] = G * tfr / 4 * sum(m[i] for i in FERT)
    return m


def run(path, steps=30):
    n = L[:]
    for _ in range(400):
        n = step(n, 5); s = sum(n); n = [a / s for a in n]
    out = [1.0]
    for k in range(steps):
        n = step(n, path(5 * (k + 1))); out.append(sum(n))
    return out


instant = run(lambda t: REPL)
slow = run(lambda t: 5 + (REPL - 5) * min(t / 40, 1))
low = run(lambda t: 1.6)

if __name__ == "__main__":
    f = Svg(660, 360, font=13)
    X = lambda t: 50 + 240 * t / 220
    Y = lambda v: 300 - 5.6 * v
    f.text(170, 28, "Demographic transition", 14, weight="bold")
    f.text(45, 52, "per 1000 per year", anchor="start")
    pts = [3 * i for i in range(74)]
    f.path([(X(t), Y(birth(t))) for t in pts] + [(X(t), Y(death(t))) for t in pts[::-1]], "none", 0, fill="#e6dfcf", close=True)
    f.path([(X(t), Y(birth(t))) for t in pts], BLUE, 2.5)
    f.path([(X(t), Y(death(t))) for t in pts], RED, 2.5, "7 4")
    f.line(X(0), 62, X(0), Y(0)); f.line(X(0), Y(0), X(220), Y(0))
    f.text(X(165), Y(34), "births", color=BLUE, anchor="start")
    f.text(X(70), Y(18), "deaths", color=RED, anchor="end")
    f.text(X(120), Y(26), "growth")
    for v in (0, 20, 40):
        f.text(X(0) - 6, Y(v) + 4, str(v), anchor="end")
    for t in (0, 100, 200):
        f.text(X(t), 318, str(t))
    f.text(170, 342, "time (years, schematic)")
    X2 = lambda t: 385 + 1.65 * t
    Y2 = lambda v: 300 - 62 * v
    f.text(510, 28, "Fertility falls at time 0", 14, weight="bold")
    f.text(375, 52, "population / initial", anchor="start")
    f.line(X2(0), 62, X2(0), Y2(0)); f.line(X2(0), Y2(0), X2(150), Y2(0))
    for d, col, da, lab, dy in ((slow, OCHRE, "2 4", "to replacement in 40 years", -10),
                                (instant, BLUE, None, "to replacement at once", -10),
                                (low, RED, "7 4", "to 1.6 at once", 20)):
        f.path([(X2(5 * k), Y2(v)) for k, v in enumerate(d)], col, 2.5, da)
        f.text(X2(150), Y2(d[-1]) + dy, lab, color=col, anchor="end", size=13) if d is not low else \
            f.text(X2(65), Y2(0.5), lab, color=col, anchor="middle", size=13)
    for v in (0, 1, 2, 3):
        f.text(X2(0) - 6, Y2(v) + 4, str(v), anchor="end")
    for t in (0, 50, 100, 150):
        f.text(X2(t), 318, str(t))
    f.text(510, 342, "time (years)")
    f.save(__file__)
