"""Patch model of succession: cover of each stage through time, and diversity against disturbance.

Left: fractions of open, herb, shrub and tree patches for a disturbance probability of 0.05 per decade.
Right: effective number of vegetation types, exp(H'), of the steady state against that probability.
Used by: content/ecology/communities/ecological-succession.md
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

# undisturbed change in one decade; rows: from open, herbs, shrubs, trees
T = [[.2, .7, .1, 0], [0, .5, .4, .1], [0, 0, .7, .3], [0, 0, 0, 1]]


def step(x, d):
    y = [(1 - d) * sum(x[i] * T[i][j] for i in range(4)) for j in range(4)]
    y[0] += d
    return y


def steady(d):
    o = d / (1 - .2 * (1 - d))
    h = (1 - d) * .7 * o / (1 - .5 * (1 - d))
    s = (1 - d) * (.1 * o + .4 * h) / (1 - .7 * (1 - d))
    return [o, h, s, (1 - d) * (.1 * h + .3 * s) / d]


def effective(x):
    v = sum(x[1:])
    return exp(-sum(p / v * log(p / v) for p in x[1:] if p > 0))


fig = Svg(660, 350, font=13)

# left panel
X0, Y0, W, H = 58, 290, 270, 230
px = lambda t: X0 + W * t / 20
py = lambda f: Y0 - H * f
fig.text(X0 + W / 2, 24, "Share of patches, d = 0.05", 14, weight="bold")
fig.line(X0, Y0, X0 + W, Y0)
fig.line(X0, Y0, X0, Y0 - H)
for t in range(0, 21, 5):
    fig.line(px(t), Y0, px(t), Y0 + 5)
    fig.text(px(t), Y0 + 20, str(t))
for f in (0, .25, .5, .75, 1):
    fig.line(X0 - 5, py(f), X0, py(f))
    fig.text(X0 - 9, py(f) + 5, f"{f:g}", anchor="end")
fig.text(X0 + W / 2, Y0 + 42, "decades since clearing")
xs = [[1, 0, 0, 0]]
for _ in range(20):
    xs.append(step(xs[-1], .05))
style = [(INK, "2 4"), (OCHRE, "8 4"), (BLUE, "10 3 2 3"), (GREEN, None)]
for k, (c, da) in enumerate(style):
    fig.path([(px(t), py(x[k])) for t, x in enumerate(xs)], c, 2.2, da)
fig.text(px(.6), py(.93), "open", anchor="start")
fig.text(px(1.7), py(.62), "herbs", color=OCHRE, anchor="start")
fig.text(px(6), py(.32), "shrubs", color=BLUE, anchor="start")
fig.text(px(13), py(.8), "trees", color=GREEN)

# right panel
X1, W1 = 400, 240
qx = lambda d: X1 + W1 * d
qy = lambda e: Y0 - H * (e - 1) / 2.2
fig.text(X1 + W1 / 2, 24, "Steady state: effective types", 14, weight="bold")
fig.line(X1, Y0, X1 + W1, Y0)
fig.line(X1, Y0, X1, Y0 - H)
for d in (0, .25, .5, .75, 1):
    fig.line(qx(d), Y0, qx(d), Y0 + 5)
    fig.text(qx(d), Y0 + 20, f"{d:g}")
for e in (1, 1.5, 2, 2.5, 3):
    fig.line(X1 - 5, qy(e), X1, qy(e))
    fig.text(X1 - 9, qy(e) + 5, f"{e:g}", anchor="end")
fig.text(X1 + W1 / 2, Y0 + 42, "disturbance probability d per decade")
ds = [.0005, .002, .005] + [.01 + .0122 * i for i in range(80)]
fig.path([(qx(d), qy(effective(steady(d)))) for d in ds], RED, 2.2)
e5 = effective(steady(.05))
fig.circle(qx(.05), qy(e5), 4.5, fill=RED)
fig.text(qx(.05) + 12, qy(e5) + 6, f"d = 0.05: {e5:.2f}", anchor="start")
fig.text(qx(.02), qy(1.12), "mostly trees", anchor="start")
fig.text(qx(.98), qy(1.12), "mostly open", anchor="end")
fig.save(__file__)
