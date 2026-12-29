"""Four patterns of cleavage set by the amount and position of yolk (not to scale), and the DNA to cytoplasm
ratio of diploid and haploid fly embryos after n divisions, relative to the threshold that ends the fast cycles.
ratio = f 2^n / (f_c 2^13), f = 1 (diploid) or 0.5 (haploid), f_c = 0.73 (between the 0.70 and 0.76 of experiments).
Used by developmental-biology/early-development/cleavage-and-blastula.
"""
import sys
from math import asin, cos, sin, pi, sqrt, log2
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

YOLK = "#ecd49a"
fig = Svg(660, 500, font=13)
R, CY = 46, 88


def low(cx, h, r=R):
    """Part of a disc of radius r below the height h (upwards from the centre), filled as yolk."""
    t = [k / 30 for k in range(31)]
    a = asin(h / r)
    pts = [(cx + r * cos(a - u * (pi + 2 * a)), CY - r * sin(a - u * (pi + 2 * a))) for u in t]
    fig.path(pts, color="none", fill=YOLK, close=True)


XS = (90, 250, 410, 570)
for x, t, a, b in zip(XS, ("Sea urchin", "Frog", "Bird, many fishes", "Insect"),
                      ("little yolk", "yolk in lower half", "yolk nearly fills egg", "yolk in the centre"),
                      ("complete, equal", "complete, unequal", "partial, a disc", "partial, at surface")):
    fig.text(x, 22, t, weight="bold", size=14)
    fig.text(x, 156, a)
    fig.text(x, 174, b, color=BLUE)
# sea urchin
fig.circle(XS[0], CY, R, width=2)
fig.line(XS[0], CY - R, XS[0], CY + R)
fig.line(XS[0] - R, CY, XS[0] + R, CY)
# frog
low(XS[1], 0)
fig.circle(XS[1], CY, R, width=2)
fig.line(XS[1], CY - R, XS[1], CY + R)
w = sqrt(R * R - 20 * 20)
fig.line(XS[1] - w, CY - 20, XS[1] + w, CY - 20)
# bird: cap of small cells above the yolk
low(XS[2], 34)
fig.circle(XS[2], CY, R, width=2)
w = sqrt(R * R - 34 * 34)
fig.line(XS[2] - w, CY - 34, XS[2] + w, CY - 34)
for d in (-20, -10, 0, 10, 20):
    fig.line(XS[2] + d, CY - sqrt(R * R - d * d), XS[2] + d, CY - 34, width=1.4)
# insect
def ell(a, b, n=48):
    return [(XS[3] + a * cos(2 * pi * k / n), CY + b * sin(2 * pi * k / n)) for k in range(n)]
fig.path(ell(66, 40), close=True)
fig.path(ell(50, 25), close=True, fill=YOLK, color="none")
for x, y in ell(58, 32.5, 20):
    fig.circle(x, y, 3, fill=INK, width=0.5)
# graph
X0, X1, Y0, Y1 = 90, 470, 450, 222
def px(n): return X0 + (n - 9.5) / 5 * (X1 - X0)
def py(r): return Y0 - (log2(r) + 4.5) / 6 * (Y0 - Y1)
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for n in range(10, 15):
    fig.line(px(n), Y0, px(n), Y0 + 5)
    fig.text(px(n), Y0 + 20, str(n))
for r, s in ((1 / 16, "1/16"), (1 / 8, "1/8"), (0.25, "1/4"), (0.5, "1/2"), (1, "1"), (2, "2")):
    fig.line(X0 - 5, py(r), X0, py(r))
    fig.text(X0 - 9, py(r) + 5, s, anchor="end")
fig.text(280, 490, "nuclear divisions completed")
fig.raw('<text transform="translate(32 336) rotate(-90)" font-size="13" text-anchor="middle" fill="#2b2724">DNA / cytoplasm</text>')
fig.line(X0, py(1), X1, py(1), OCHRE, 2, "3 5")
fig.text(480, py(1) + 5, "threshold", anchor="start", color=OCHRE)
for f, last, c, d in ((1, 13, BLUE, None), (0.5, 14, RED, "7 4")):
    val = [(n, f * 2 ** n / (0.73 * 2 ** 13)) for n in range(10, last + 1)]
    fig.path([(px(n), py(r)) for n, r in val], color=c, dash=d)
    for n, r in val:
        if f == 1:
            fig.circle(px(n), py(r), 5, fill=BLUE, stroke=BLUE)
        else:
            fig.rect(px(n) - 5, py(r) - 5, 10, 10, fill="#fbf8f2", stroke=RED, width=2)
fig.circle(490, 322, 5, fill=BLUE, stroke=BLUE)
fig.text(504, 327, "diploid:", anchor="start", color=BLUE)
fig.text(504, 344, "stops after 13", anchor="start", color=BLUE)
fig.rect(485, 372, 10, 10, stroke=RED, width=2)
fig.text(504, 382, "haploid:", anchor="start", color=RED)
fig.text(504, 399, "stops after 14", anchor="start", color=RED)
fig.save(__file__)
