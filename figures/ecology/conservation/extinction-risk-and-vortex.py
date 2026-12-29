"""Extinction risk against population ceiling, used by ecology/conservation/small-population-extinction.

Each year N' is Poisson with mean L*N, cut at the ceiling K; the start is N = K. The exact Markov
chain gives the probability of N = 0 after 100 years. Dashed: L = sqrt(1.12) every year (chance in
births and deaths only). Solid: L = 1.4 or 0.8 with equal probability (good and bad years too),
which has the same geometric mean. Right: the feedback called extinction vortex.
"""
import sys
from math import exp, lgamma, log, log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE


def risk(K, years, T=100):
    p = [0.0] * K + [1.0]
    for _ in range(T):
        q = [0.0] * (K + 1)
        for lam in years:
            for n, pn in enumerate(p):
                pn /= len(years)
                if n == 0:
                    q[0] += pn
                elif pn > 1e-13:
                    mu, tot = lam * n, 0.0
                    lo = max(0, int(mu - 7 * sqrt(mu)))
                    f = exp(-mu + lo * log(mu) - lgamma(lo + 1))
                    for k in range(lo, K):
                        q[k] += pn * f
                        tot += f
                        f *= mu / (k + 1)
                    q[K] += pn * max(0.0, 1 - tot)
        p = q
    return p[0]


if __name__ == "__main__":
    fig = Svg(660, 340, 13)
    X0, X1, Y0, Y1 = 58, 345, 275, 45
    px = lambda K: X0 + (X1 - X0) * log10(K / 10) / log10(50)
    py = lambda r: Y0 - (Y0 - Y1) * r
    fig.line(X0, Y0, X1, Y0)
    fig.line(X0, Y0, X0, Y1)
    for K in (10, 20, 50, 100, 200, 500):
        fig.line(px(K), Y0, px(K), Y0 + 5)
        fig.text(px(K), Y0 + 20, str(K))
    for r in (0, 0.2, 0.4, 0.6, 0.8, 1):
        fig.line(X0 - 5, py(r), X0, py(r))
        fig.text(X0 - 9, py(r) + 4, f"{r:g}", anchor="end")
    fig.text(12, 22, "Probability of extinction within 100 years", weight="bold", anchor="start")
    fig.text((X0 + X1) / 2, 318, "largest population the habitat holds, K")
    fig.line(X0, py(0.05), X1, py(0.05), INK, 1.1, "2 4")
    fig.text(X1 + 4, py(0.05) + 4, "5%", anchor="start")
    grid = lambda a, b, n: [round(a * (b / a) ** (i / n)) for i in range(n + 1)]
    fig.path([(px(K), py(risk(K, (sqrt(1.12),)))) for K in grid(10, 160, 22)], BLUE, 2.3, "7 4")
    fig.path([(px(K), py(risk(K, (1.4, 0.8)))) for K in grid(10, 500, 26)], RED, 2.3)
    fig.text(px(62), py(0.56), "good and", color=RED, anchor="start")
    fig.text(px(62), py(0.56) + 17, "bad years too", color=RED, anchor="start")
    fig.text(X0 + 8, py(0.2), "births and", color=BLUE, anchor="start")
    fig.text(X0 + 8, py(0.2) + 17, "deaths only", color=BLUE, anchor="start")

    fig.text(525, 22, "Extinction vortex", weight="bold")
    boxes = [(525, 65, "small population"), (585, 145, "drift, inbreeding"),
             (525, 225, "lower survival"), (465, 145, "random losses")]
    for (x, y, s), w in zip(boxes, (130, 118, 130, 118)):
        fig.rect(x - w / 2, y - 20, w, 40, rx=6, width=1.4)
        if s == "lower survival":
            fig.text(x, y - 3, "fewer births,")
            fig.text(x, y + 13, "more deaths")
        else:
            fig.text(x, y + 5, s)
    fig.arrow(555, 87, 575, 122)
    fig.arrow(495, 87, 475, 122)
    fig.arrow(575, 167, 555, 202)
    fig.arrow(475, 167, 495, 202)
    fig.path([(460, 225), (394, 225), (394, 65), (452, 65)], RED, 1.8)
    fig.arrow(446, 65, 459, 65, RED, 1.8)
    fig.text(525, 270, "numbers fall again", color=RED)
    fig.save(__file__)
