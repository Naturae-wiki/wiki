"""Thermodynamic-style AND/NOT model of the even-skipped stripe 2 enhancer: activators Bicoid and Hunchback,
repressors Giant and Krueppel. Top: input profiles; bottom: output, normal and without each repressor.
All profiles and thresholds are illustrative. x is the fraction of embryo length.
Used by developmental-biology/patterning-and-differentiation/drosophila-segmentation.
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

sig = lambda u: 1 / (1 + exp(-u))
bcd = lambda x: exp(-x / 0.2)
hb = lambda x: sig(-(x - 0.47) / 0.02)
gt = lambda x: sig((x - 0.17) / 0.02) * sig(-(x - 0.34) / 0.02)
kr = lambda x: exp(-(x - 0.5) ** 2 / (2 * 0.05 ** 2))
hill = lambda c, k, n: c ** n / (c ** n + k ** n)


def rate(x, G=1, K=1):
    return hill(bcd(x), 0.1, 3) * hill(hb(x), 0.3, 2) * (1 - hill(G * gt(x), 0.2, 2)) * (1 - hill(K * kr(x), 0.2, 2))


fig = Svg(660, 440, font=13)
X0, W, LO, HI, H = 60, 440, 0.2, 0.6, 140
px = lambda x: X0 + W * (x - LO) / (HI - LO)
xs = [LO + (HI - LO) * i / 80 for i in range(81)]


def axes(base, title):
    fig.text(X0, base - H - 14, title, size=14, weight="bold", anchor="start")
    fig.line(X0, base, X0 + W, base)
    fig.line(X0, base, X0, base - H)
    for v in (0, 0.5, 1):
        fig.line(X0 - 5, base - v * H, X0, base - v * H)
        fig.text(X0 - 9, base - v * H + 4, f"{v:g}", anchor="end")
    for v in (0.2, 0.3, 0.4, 0.5, 0.6):
        fig.line(px(v), base, px(v), base + 5)
        fig.text(px(v), base + 19, f"{100 * v:.0f}")


def curve(base, f, color, dash=None, width=2.2):
    fig.path([(px(x), base - H * f(x)) for x in xs], color, width, dash)


def key(y, color, dash, name):
    fig.line(520, y - 4, 552, y - 4, color, 2.2, dash)
    fig.text(560, y, name, color=color, anchor="start")


A, B = 178, 376
axes(A, "Inputs: protein concentration (relative)")
for i, (f, c, d, n) in enumerate(((bcd, BLUE, None, "Bicoid +"), (hb, GREEN, "8 4", "Hunchback +"),
                                  (gt, OCHRE, "2 4", "Giant −"), (kr, RED, "10 3 2 3", "Krüppel −"))):
    curve(A, f, c, d)
    key(80 + 24 * i, c, d, n)
axes(B, "Output: activity of the stripe 2 enhancer")
xx = [x for x in xs]
fig.path([(px(LO), B)] + [(px(x), B - H * rate(x)) for x in xs] + [(px(HI), B)], INK, 2.4, fill="#d9d2c4")
curve(B, lambda x: rate(x, G=0), OCHRE, "2 4")
curve(B, lambda x: rate(x, K=0), RED, "10 3 2 3")
key(290, INK, None, "normal")
key(314, OCHRE, "2 4", "no Giant")
key(338, RED, "10 3 2 3", "no Krüppel")
fig.text(X0 + W / 2, 416, "position, % of embryo length from the anterior end")
fig.save(__file__)

if __name__ == "__main__":
    for x in (0.30, 0.39, 0.48):
        print(x, *[round(v, 3) for v in (hill(bcd(x), .1, 3), hill(hb(x), .3, 2), hill(gt(x), .2, 2), hill(kr(x), .2, 2), rate(x))])
    g = [i / 1e4 for i in range(2000, 6000)]
    for a in (dict(), dict(G=0), dict(K=0)):
        m = max(rate(x, **a) for x in g); on = [x for x in g if rate(x, **a) > 0.5 * max(rate(z) for z in g)]
        print(a, "max", round(m, 3), "at", max(g, key=lambda x: rate(x, **a)), "half-max", on[0], on[-1])
