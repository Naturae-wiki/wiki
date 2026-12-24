"""Simulated Wright-Fisher drift: four populations of N = 20 and four of N = 500 (left and centre),
and the expected heterozygosity H_t/H_0 = (1 - 1/2N)^t for both sizes (right).

Used by content/evolutionary-biology/population-genetics/genetic-drift.md
"""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE

GEN, T, B, W = 60, 62, 270, 165
random.seed(4)


def run(N):
    p, out = 0.5, [0.5]
    for _ in range(GEN):
        p = sum(random.random() < p for _ in range(2 * N)) / (2 * N)
        out.append(p)
    return out


fig = Svg(660, 330, font=14)


def axes(x0, title, xlabel="generation"):
    fig.line(x0, B, x0 + W, B)
    fig.line(x0, B, x0, T)
    for k in range(3):
        fig.line(x0 + W * k / 2, B, x0 + W * k / 2, B + 5)
        fig.text(x0 + W * k / 2, B + 20, str(GEN * k // 2), 13)
        fig.line(x0 - 5, B - (B - T) * k / 2, x0, B - (B - T) * k / 2)
        fig.text(x0 - 8, B - (B - T) * k / 2 + 5, ("0", "0.5", "1")[k], 13, anchor="end")
    fig.text(x0 + W / 2, B + 42, xlabel)
    fig.text(x0 + W / 2, 24, title[0], weight="bold")
    fig.text(x0 + W / 2, 44, title[1], 13)


def pts(x0, ys):
    return [(x0 + W * i / GEN, B - (B - T) * y) for i, y in enumerate(ys)]


for x0, N, c in ((40, 20, RED), (260, 500, BLUE)):
    axes(x0, (f"N = {N}", "allele frequency p"))
    ends = []
    for _ in range(4):
        r = run(N)
        ends.append(r[-1])
        stop = next((i for i, p in enumerate(r) if p in (0, 1)), GEN)
        fig.path(pts(x0, r[:stop + 1]), c, 1.3)
        if stop < GEN:
            fig.circle(x0 + W * stop / GEN, B - (B - T) * r[stop], 3.5, c, c)
    print(N, sorted(ends))
axes(480, ("Expected decay", "heterozygosity, H_t / H_0"))
for N, c, d in ((500, BLUE, None), (20, RED, "7 4")):
    fig.path(pts(480, [(1 - 1 / (2 * N)) ** t for t in range(GEN + 1)])[::2], c, 2.4, d)
fig.text(570, B - (B - T) * 0.85, "N = 500", 13, BLUE)
fig.text(520, B - (B - T) * 0.25, "N = 20", 13, RED)
fig.save(__file__)
