"""Two ways a mutualism can fail: cheats spread, or both partners fall below a threshold density.

Left: share of cooperating symbionts when helping costs c = 0.1, without and with host sanctions s = 0.3.
Right: steady density of two equal, obligate partners against their death rate m; fold at m = 0.468.
Used by: content/ecology/species-interactions/mutualism.md
"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350, font=13)
Y0, H = 290, 225


def axes(x0, w, xt, yt, fx, fy, title, xlabel):
    fig.text(x0 + w / 2, 24, title, 14, weight="bold")
    fig.line(x0, Y0, x0 + w, Y0)
    fig.line(x0, Y0, x0, Y0 - H - 5)
    for v in xt:
        fig.line(fx(v), Y0, fx(v), Y0 + 5)
        fig.text(fx(v), Y0 + 20, f"{v:g}")
    for v in yt:
        fig.line(x0 - 5, fy(v), x0, fy(v))
        fig.text(x0 - 9, fy(v) + 5, f"{v:g}", anchor="end")
    fig.text(x0 + w / 2, Y0 + 42, xlabel)


# left: odds of cooperators multiply by (1-c)/(1-s) each generation
px = lambda t: 52 + 266 * t / 80
py = lambda x: Y0 - H * x
axes(52, 266, (0, 20, 40, 60, 80), (0, .25, .5, .75, 1), px, py, "Share of cooperators", "symbiont generations")
share = lambda x0, g, t: 1 / (1 + (1 - x0) / x0 / g ** t)
fig.path([(px(t), py(share(.99, .9, t))) for t in range(81)], RED, 2.3, "7 4")
fig.path([(px(t), py(share(.5, .9 / .7, t))) for t in range(81)], GREEN, 2.3)
fig.text(px(47), py(.52), "no sanctions", color=RED, anchor="start")
fig.text(px(5), py(.42), "sanctions", color=GREEN, anchor="start")
fig.circle(px(0), py(.5), 4, fill=GREEN)
fig.circle(px(0), py(.99), 4, fill=RED)

# right: 0.002 N^2 + (m - 0.9) N + 50 m = 0
qx = lambda m: 398 + 240 * m / .6
qy = lambda n: Y0 - H * n / 450
axes(398, 240, (0, .2, .4, .6), (0, 100, 200, 300, 400), qx, qy, "Density of each partner", "death rate m, per year")
mc = (2.2 - sqrt(1.6)) / 2
root = lambda m, s: ((.9 - m) + s * sqrt(max(0, (.9 - m) ** 2 - .4 * m))) / .004
ms = [mc * (1 - (1 - i / 40) ** 2) for i in range(41)]
fig.path([(qx(m), qy(root(m, 1))) for m in ms], BLUE, 2.4)
fig.path([(qx(m), qy(root(m, -1))) for m in ms], INK, 1.8, "3 4")
fig.line(qx(0), qy(0), qx(.6), qy(0), BLUE, 3)
fig.arrow(qx(mc), qy(98), qx(mc), qy(8), RED)
fig.text(qx(.2), qy(385), "stable", color=BLUE, anchor="start")
fig.text(qx(.15), qy(50), "threshold", anchor="start")
fig.text(qx(mc) + 8, qy(130), "collapse", color=RED, anchor="start")
fig.save(__file__)
