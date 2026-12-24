"""Left: spread of a favoured allele (s = 0.05) when dominant, additive or recessive.
Right: heterozygote advantage (s = 0.12, t = 0.8), approach to p = 0.87 from both sides.

Used by content/evolutionary-biology/population-genetics/selection-at-one-locus.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN


def run(p, w, n):
    out = [p]
    for _ in range(n):
        q = 1 - p
        p = p * (p * w[0] + q * w[1]) / (p * p * w[0] + 2 * p * q * w[1] + q * q * w[2])
        out.append(p)
    return out


T, B = 60, 320
Y = lambda p: B - p * (B - T)
fig = Svg(660, 380, font=14)


def panel(L, R, tmax, ticks, title):
    fig.text((L + R) / 2, 24, title, weight="bold")
    fig.line(L, B, R, B)
    fig.line(L, B, L, T)
    for v in (0, 0.5, 1):
        fig.line(L - 5, Y(v), L, Y(v))
        fig.text(L - 9, Y(v) + 5, f"{v:g}", 13, anchor="end")
    for t in ticks:
        x = L + t / tmax * (R - L)
        fig.line(x, B, x, B + 5)
        fig.text(x, B + 20, str(t), 13)
    fig.text((L + R) / 2, 362, "generations")
    fig.text(L - 30, 46, "frequency p", 13, anchor="start")
    return lambda t: L + t / tmax * (R - L)


X = panel(50, 370, 2400, (0, 800, 1600, 2400), "Favoured allele, s = 0.05")
for h, c, d in ((0, BLUE, None), (0.5, INK, "8 4"), (1, RED, "2 4")):
    tr = run(0.01, (1, 1 - h * 0.05, 0.95), 2400)
    ts = sorted(set(range(0, 600, 12)) | set(range(600, 1700, 60)) | set(range(1700, 2100, 12)) | set(range(2100, 2401, 60)))
    fig.path([(X(t), Y(tr[t])) for t in ts], c, 2.4, d)
fig.text(X(560), Y(0.80), "dominant", 13, BLUE, "start")
fig.line(X(205), Y(0.58), X(520), Y(0.58), INK, 1)
fig.text(X(540), Y(0.56), "additive", 13, INK, "start")
fig.text(X(1850), Y(0.42), "recessive", 13, RED, "end")
X = panel(440, 640, 60, (0, 20, 40, 60), "Heterozygote advantage")
for p0, c, d in ((0.02, BLUE, None), (0.99, RED, "8 4")):
    fig.path([(X(t), Y(p)) for t, p in enumerate(run(p0, (0.88, 1, 0.2), 60))], c, 2.4, d)
fig.text(X(12), Y(0.40), "from p = 0.02", 13, BLUE, "start")
fig.text(X(20), Y(0.99), "from p = 0.99", 13, RED, "start")
fig.text(X(22), Y(0.72), "both reach 0.87", 13, INK, "start")
fig.save(__file__)
