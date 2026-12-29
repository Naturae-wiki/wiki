"""Left: two pedigrees of 8 cells, with an early and a late mutation. Right: probability of at least
n resistant colonies in a culture, for mutations during growth (Luria-Delbruck distribution) and for
changes induced on the plate (Poisson), both with an average of m = 1 event; dots: the 40 simulated
cultures quoted in the page.

Used by content/genetics/mutation-and-repair/luria-delbruck-experiment.md
"""
import sys
from math import exp, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, PAPER

DATA = [0] * 13 + [1] * 10 + [2] * 4 + [3, 3, 4, 4, 5, 5, 8, 8, 10, 10, 12, 26, 282]
assert len(DATA) == 40
fig = Svg(660, 400, font=14)


def tree(top, mutant, title):
    """mutant = (generation, index) of the first resistant cell; 4 generations, 0 to 3."""
    X = lambda g, i: 20 + (i + 0.5) * 240 / 2 ** g
    Y = lambda g: top + 36 * g
    res = lambda g, i: g >= mutant[0] and i >> (g - mutant[0]) == mutant[1]
    fig.text(140, top - 20, title, weight="bold")
    d = "".join(f"M{X(g, i):g},{Y(g)}L{X(g - 1, i // 2):g},{Y(g - 1)}" for g in (1, 2, 3) for i in range(2 ** g))
    fig.raw(f'<path d="{d}" stroke="{INK}" stroke-width="1.4"/>')
    for g in range(4):
        for i in range(2 ** g):
            fig.circle(X(g, i), Y(g), 8, RED if res(g, i) else PAPER)
            if res(g, i):
                fig.text(X(g, i), Y(g) + 4.5, "r", 13, PAPER, weight="bold")


tree(46, (1, 1), "Early mutation: 4 of 8")
tree(232, (3, 2), "Late mutation: 1 of 8")
fig.text(140, 376, "r = resistant cell", 13)

L, R, T, B = 350, 640, 46, 330
NMAX, PMIN = 1000, 1e-3
X = lambda n: L + log10(n) / 3 * (R - L)
fig.text((L + R) / 2, 26, "Cultures with at least n colonies", weight="bold")
fig.line(L, B, R, B)
fig.line(L, B, L, T)
for n in (1, 10, 100, 1000):
    fig.line(X(n), B, X(n), B + 5)
    fig.text(X(n), B + 20, str(n), 13)
for p, s in ((1, "1"), (0.1, "0.1"), (0.01, "0.01"), (0.001, "0.001")):
    y = T - log10(p) / 3 * (B - T)
    fig.line(L - 5, y, L, y)
    fig.text(L - 9, y + 5, s, 13, anchor="end")
Y = lambda p: T - log10(p) / 3 * (B - T)
fig.text((L + R) / 2, 372, "resistant colonies n")
m = 1.0
ld = [exp(-m)]
for k in range(1, NMAX):
    ld.append(m / k * sum(ld[i] / (k - i + 1) for i in range(k)))
po = [exp(-m)]
for k in range(1, 12):
    po.append(po[-1] * m / k)
tail = lambda p, n: 1 - sum(p[:n])
ns = sorted({round(10 ** (i / 20)) for i in range(60)})
fig.path([(X(n), Y(tail(ld, n))) for n in ns if tail(ld, n) > PMIN], RED, 2.4)
pts = [(n, tail(po, n)) for n in range(1, 8)]
(a, pa), (b, pb) = [q for q in pts if q[1] > PMIN][-1], [q for q in pts if q[1] <= PMIN][0]
t = (log10(PMIN) - log10(pa)) / (log10(pb) - log10(pa))
end = (X(a) + t * (X(b) - X(a)), Y(PMIN))
fig.path([(X(n), Y(p)) for n, p in pts if p > PMIN] + [end], BLUE, 2.4, "7 4")
for n in sorted(set(DATA) - {0}):
    fig.circle(X(n), Y(sum(x >= n for x in DATA) / 40), 3.5, INK, INK, 1)
fig.text(X(17), Y(0.135), "arising during growth", 13, RED, "start")
fig.text(X(7), Y(0.0035), "induced on the plate", 13, BLUE, "start")
fig.save(__file__)
