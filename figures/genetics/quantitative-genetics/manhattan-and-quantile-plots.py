"""Simulated case-control studies (allelic chi-squared test, random seed fixed).
Left: 600 variants on 5 chromosomes, 2000 cases and 2000 controls; chromosomes are mosaics of
10 founder haplotypes and neighbours share patterns of founders, so they are correlated; one variant on chromosome 3 has odds ratio 1.4.
Right: expected against observed -log10 p for 600 independent variants without any effect,
when cases and controls have the same mixture of two populations, or 60:40 and 40:60.

Used by content/genetics/quantitative-genetics/genome-wide-association-studies.md
"""
import random
import sys
from math import erfc, log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

rnd = random.Random(7)
N, CH, M, K = 4000, 5, 120, 10          # alleles per group, chromosomes, variants each, founders


def logp(a, b, n=N):
    m = (a + b) / (2 * n)
    if m in (0, 1):
        return 0
    return -log10(erfc(abs(a - b) / n / sqrt(2 * m * (1 - m) / n) / sqrt(2)))


def draw(n, p):
    return min(n, max(0, round(rnd.gauss(n * p, sqrt(n * p * (1 - p))))))


scan = []
for ch in range(CH):
    causal, F = 66 if ch == 2 else None, []
    for i in range(M):
        if i % 20 == 0:                 # a block of 20 variants shares 4 patterns of founders
            pats = [set(rnd.sample(range(K), rnd.choice((3, 4, 5)))) for _ in range(4)]
            if causal and i == 60:
                pats[0] = {0, 1, 2}
        pat = set(rnd.choice(pats))
        if rnd.random() < 0.6:          # often changed in one founder
            pat ^= {rnd.randrange(K)}
        F.append([int(k in pat) for k in range(K)])
    if causal:
        F[causal] = [1, 1, 1] + [0] * 7
    counts = [[0] * M, [0] * M]
    for group in (0, 1):
        for _ in range(N):
            # founder at the anchor variant, with the causal allele enriched in cases
            pos = causal or 0
            if causal:
                odds = 3 / 7 * (1.4 if group == 0 else 1)
                k0 = rnd.randrange(3) if rnd.random() < odds / (1 + odds) else 3 + rnd.randrange(7)
            else:
                k0 = rnd.randrange(K)
            for rng in (range(pos, M), range(pos - 1, -1, -1)):
                k = k0
                for i in rng:
                    if i != pos and rnd.random() < 0.06:
                        k = rnd.randrange(K)
                    counts[group][i] += F[i][k]
    scan.append([logp(a, b) for a, b in zip(*counts)])

qq = {}
for name, f in (("same", (0.5, 0.5)), ("diff", (0.6, 0.4))):
    v = []
    for _ in range(600):
        base = rnd.uniform(0.15, 0.85)
        d = rnd.gauss(0, 0.035)
        p1, p2 = (min(0.98, max(0.02, base + e)) for e in (d, -d))
        a, b = (draw(round(N * g), p1) + draw(round(N * (1 - g)), p2) for g in f)
        v.append(logp(a, b))
    qq[name] = sorted(v, reverse=True)
    med = sorted(v)[300]
    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if -log10(erfc(sqrt(mid / 2))) < med else (lo, mid)
    print(name, "lambda", round(lo / 0.4549, 2), "max", round(max(v), 2))
print("scan maxima", [round(max(c), 2) for c in scan], "causal", round(scan[2][66], 2))

T, B, TOP = 60, 310, 14
Y = lambda v: B - v / TOP * (B - T)
fig = Svg(660, 375, font=14)


def dots(points, color, width):
    pts, d, px, py = sorted({(round(x), round(y)) for x, y in points}), "", 0, 0
    for x, y in pts:
        d, px, py = d + (f"m{x - px} {y - py}h0" if d else f"M{x} {y}h0"), x, y
    fig.raw(f'<path d="{d}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" fill="none"/>')


def axes(L, R, title):
    fig.text((L + R) / 2, 22, title, weight="bold")
    fig.text(L - 32, 46, "\u2212log_{10} p", 13, anchor="start")
    fig.line(L, B, R, B)
    fig.line(L, B, L, T)
    for v in (0, 4, 8, 12):
        fig.line(L - 5, Y(v), L, Y(v))
        fig.text(L - 9, Y(v) + 5, str(v), 13, anchor="end")


L, R = 50, 385
axes(L, R, "Scan of 600 variants")
W = (R - L) / CH
for ch, vals in enumerate(scan):
    dots([(L + W * (ch + 0.06 + 0.88 * i / M), Y(v)) for i, v in enumerate(vals)], (BLUE, INK)[ch % 2], 4)
    fig.text(L + W * (ch + 0.5), B + 20, str(ch + 1), 13)
xc = L + W * (2 + 0.06 + 0.88 * 66 / M)
yc = Y(scan[2][66])
fig.circle(xc, yc, 6, stroke=RED, width=2)
fig.text(xc + 14, yc + 4, "causal variant", 13, RED, "start")
thr = -log10(0.05 / 600)
fig.line(L, Y(thr), R, Y(thr), RED, 1.5, "7 4")
fig.text(L + 6, Y(thr) - 7, "0.05/600", 13, RED, "start")
fig.text((L + R) / 2, 350, "position, by chromosome")

L, R = 455, 645
axes(L, R, "No variant has an effect")
X = lambda v: L + v / 3.2 * (R - L)
for v in (0, 1, 2, 3):
    fig.line(X(v), B, X(v), B + 5)
    fig.text(X(v), B + 20, str(v), 13)
fig.path([(X(0), Y(0)), (X(3.2), Y(3.2))], INK, 1.3, "5 4")
for name, col, w in (("diff", RED, 6), ("same", BLUE, 3)):
    dots([(X(-log10((i + 0.5) / 600)), Y(v)) for i, v in enumerate(qq[name])], col, w)
fig.text(X(0.15), Y(11.2), "60:40 against", 13, RED, "start")
fig.text(X(0.15), Y(10.2), "40:60 (large dots)", 13, RED, "start")
fig.text(X(3.2), Y(0.5), "same mixture (small)", 13, BLUE, "end")
fig.text(L + 40, 350, "expected \u2212log_{10} p", anchor="start")
fig.save(__file__)
