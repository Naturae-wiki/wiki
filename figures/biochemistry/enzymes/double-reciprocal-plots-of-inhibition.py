"""Double reciprocal plots for competitive, uncompetitive and mixed inhibition, computed from
v = v_max [S] / (a K_M + b [S]) with the factors a, b written in each panel.

Used by content/biochemistry/enzymes/enzyme-inhibition.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 330)
SX, SY, Y = 47, 36, 262           # pixels per unit of K_M/[S] and v_max/v


def panel(x0, title, a, b):
    ox = x0 + 72                  # position of the vertical axis

    def p(x, y):
        return ox + SX * x, Y - SY * y
    fig.text(x0 + 103, 20, title, 15, weight="bold")
    fig.arrow(x0, Y, x0 + 206, Y)
    fig.arrow(ox, Y + 6, ox, 45)
    for t in (-1, 1, 2):
        fig.line(*p(t, 0), p(t, 0)[0], Y + 5)
        fig.text(p(t, 0)[0], Y + 20, str(t).replace("-", "−"), 13)
    for t in (1, 3, 5):
        fig.line(ox - 4, p(0, t)[1], ox, p(0, t)[1])
        if t == 1:
            fig.text(ox + 9, p(0, t)[1] + 16, "1", 13, anchor="start")
        else:
            fig.text(ox - 7, p(0, t)[1] + 5, str(t), 13, anchor="end")
    fig.text(x0 + 103, Y + 44, "K_M / [S]", 14)
    fig.text(ox - 8, 50, "v_{max} / v", 14, anchor="end")
    for f, g, c, d in ((1, 1, BLUE, None), (a, b, RED, "7 4")):
        end = min(2.5, (5.4 - g) / f)
        fig.line(*p(-g / f, 0), *p(end, g + f * end), c, 2.4, d)
    fig.text(*p(1.95, 2.15), "no I", 14, BLUE, "start")
    e = min(2.5, (5.4 - b) / a)
    fig.text(p(e, 0)[0] + 4, p(0, b + a * e)[1] - 5, "with I", 14, RED)
    fig.text(x0 + 103, Y + 62, f"α = {a},  α′ = {b}", 13)


panel(8, "Competitive", 2.5, 1)
panel(226, "Uncompetitive", 1, 1.5)
panel(444, "Mixed", 2.5, 1.5)
fig.save(__file__)
