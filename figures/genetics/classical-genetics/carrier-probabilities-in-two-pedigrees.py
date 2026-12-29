"""Two pedigrees with the probability that each person carries the recessive allele. (a) Autosomal recessive, with a
marriage of first cousins. (b) X-linked recessive, with two unaffected sons as evidence. All probabilities are
computed by listing every combination of genotypes that agrees with the phenotypes shown.

Used by content/genetics/classical-genetics/pedigree-analysis.md
"""
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

HALF = F(1, 2)


def solve(order, parents, founders, affected, ask, kind, sex):
    """Posterior P(exactly one copy, all copies possible) for the people in ask. Genotype = (maternal, paternal) alleles;
    in X-linked males only the maternal allele counts. Founders have a fixed list of genotypes with weights."""
    total, hit = F(0), {a: F(0) for a in ask}

    def options(p, g):
        if p in founders:
            return founders[p]
        dad, mum = g[parents[p][0]], g[parents[p][1]]
        if kind == "X":
            pat = [(0, F(1))] if sex[p] == "m" else [(dad[0], F(1))]
        else:
            pat = [(a, HALF) for a in dad]
        return [((m, d), HALF * w) for m in mum for d, w in pat]

    def walk(i, g, w):
        nonlocal total
        if i == len(order):
            total += w
            for a in ask:
                hit[a] += w * (sum(g[a]) == 1)
            return
        p = order[i]
        for geno, q in options(p, g):
            n = 1 if kind == "X" and sex[p] == "m" else 2
            if p in affected and affected[p] is not None and (sum(geno) >= n) != affected[p]:
                continue
            walk(i + 1, {**g, p: geno}, w * q)

    walk(0, {}, F(1))
    return {a: hit[a] / total for a in ask}, total


ANY = [(g, F(1, 4)) for g in product((0, 1), repeat=2)]      # flat prior: only Aa x Aa survives the evidence
FREE = [((0, 0), F(1))]
# (a) an affected child of unaffected parents
order = ["I1", "I2", "II1", "II2", "II3", "II4", "II5", "III1", "III2"]
par = {"II2": ("I1", "I2"), "II3": ("I1", "I2"), "II4": ("I1", "I2"), "III1": ("II1", "II2"), "III2": ("II4", "II5")}
fnd = {"I1": ANY, "I2": ANY, "II1": FREE, "II5": FREE}
aff = {p: False for p in order} | {"II3": True}
A, _ = solve(order, par, fnd, aff, ["I1", "I2", "II2", "II4", "III1", "III2"], "A", {})
assert (A["I1"], A["II2"], A["III1"]) == (1, F(2, 3), F(1, 3))
_, t0 = solve(order, par, fnd, aff, [], "A", {})
_, t1 = solve(order + ["IV1"], par | {"IV1": ("III1", "III2")}, fnd, aff | {"IV1": True}, [], "A", {})
risk_a = t1 / t0
# (b) I2 is a known carrier (affected brother and affected son)
sexb = {"I1": "m", "I2": "f", "II1": "m", "II2": "f", "II3": "m", "III1": "m", "III2": "m", "III3": "m"}
orderb = ["I1", "I2", "II1", "II2", "II3", "III1", "III2"]
parb = {"II1": ("I1", "I2"), "II2": ("I1", "I2"), "III1": ("II3", "II2"), "III2": ("II3", "II2"), "III3": ("II3", "II2")}
fndb = {"I1": FREE, "I2": [((1, 0), F(1))], "II3": FREE}
affb = {"II1": True, "III1": False, "III2": False}
B0, _ = solve(orderb[:5], parb, fndb, affb, ["II2"], "X", sexb)
B1, s0 = solve(orderb, parb, fndb, affb, ["II2"], "X", sexb)
_, s1 = solve(orderb + ["III3"], parb, fndb, affb | {"III3": True}, [], "X", sexb)
risk_b = s1 / s0

fig = Svg(660, 420)
R = 13


def person(x, y, sex, lab, below="", filled=False, ask=False, col=RED):
    fill = INK if filled else "#fff"
    if sex == "m":
        fig.rect(x - R, y - R, 2 * R, 2 * R, fill, INK, 1.7)
    elif sex == "f":
        fig.circle(x, y, R, fill, INK, 1.7)
    else:
        fig.path([(x, y - 16), (x + 16, y), (x, y + 16), (x - 16, y)], INK, 1.7, fill=fill, close=True)
    if ask:
        fig.text(x, y + 5, "?", 14, weight="bold")
    fig.text(x + R + 3, y - R + 1, lab, 13, anchor="start")
    if below:
        fig.text(x, y + 30, below, 14, col, weight="bold")


def couple(x1, x2, y, kids, ykid, double=False):
    for d in ((-2.5, 2.5) if double else (0,)):
        fig.line(x1 + R, y + d, x2 - R, y + d)
    xm, yb = (x1 + x2) / 2, ykid - 32
    fig.line(xm, y + (2.5 if double else 0), xm, yb)
    if len(kids) > 1:
        fig.line(min(kids), yb, max(kids), yb)
    for k in kids:
        fig.line(k, yb, k, ykid - (16 if len(kids) == 1 and double else R))


fr = str


Y = [70, 166, 262, 358]
fig.text(16, 26, "(a) Autosomal recessive", anchor="start", weight="bold")
fig.text(376, 26, "(b) X-linked recessive", anchor="start", weight="bold")
for lab, y in zip(("I", "II", "III", "IV"), Y):
    fig.text(16, y + 5, lab, 14, anchor="start", weight="bold")
for lab, y in zip(("I", "II", "III"), Y):
    fig.text(376, y + 5, lab, 14, anchor="start", weight="bold")
couple(144, 224, Y[0], [112, 184, 256], Y[1])
couple(54, 112, Y[1], [83], Y[2])
couple(256, 314, Y[1], [285], Y[2])
couple(83, 285, Y[2], [184], Y[3], double=True)
person(144, Y[0], "m", "1", fr(A["I1"]))
person(224, Y[0], "f", "2", fr(A["I2"]))
person(54, Y[1], "m", "1", "0")
person(112, Y[1], "f", "2", fr(A["II2"]))
person(184, Y[1], "f", "3", filled=True)
person(256, Y[1], "m", "4", fr(A["II4"]))
person(314, Y[1], "f", "5", "0")
person(83, Y[2], "m", "1", fr(A["III1"]))
person(285, Y[2], "f", "2", fr(A["III2"]))
person(184, Y[3], "?", "1", ask=True)
fig.text(184, Y[3] + 38, f"P(affected) = {risk_a}", 14, BLUE, weight="bold")

fig.line(494 + R, Y[0], 574 - R, Y[0])
couple(494, 574, Y[0], [464, 534], Y[1])
fig.path([(574, Y[0] - R), (574, 40), (634, 40), (634, Y[0] - R)], INK, 1.6)
couple(534, 614, Y[1], [504, 574, 634], Y[2])
person(494, Y[0], "m", "1")
person(574, Y[0], "f", "2", "1")
person(634, Y[0], "m", "3", filled=True)
person(464, Y[1], "m", "1", filled=True)
person(534, Y[1], "f", "2")
person(614, Y[1], "m", "3")
person(504, Y[2], "m", "1")
person(574, Y[2], "m", "2")
person(634, Y[2], "m", "3", ask=True)
fig.text(376, 322, f"II-2 before her sons: {B0['II2']}", 14, RED, "start", "bold")
fig.text(376, 344, f"with two unaffected sons: {B1['II2']}", 14, RED, "start", "bold")
fig.text(376, 366, f"P(next son affected) = {risk_b}", 14, BLUE, "start", "bold")
fig.save(__file__)
