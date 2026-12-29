"""Left: schematic hormone levels in an insect with a pupa and the outcome of each moult (not data).
Right: occupied receptors R C/(K + C) in tadpole hindlimb and tail; the crossing of a common threshold
fixes the order in which the tissues respond. K = 2 nM and the receptor amounts are illustrative; the
hormone levels at stages 54 and 62 combine plasma T3 and T4 / 5.5.
Used by developmental-biology/growth-and-form/metamorphosis.
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

K, LIMB, TAIL = 2.0, 10.0, 1.3
C54, C62 = 0.66 / 5.5, 7.9 + 9.7 / 5.5


def crit(r):
    return K / (r - 1)


fig = Svg(660, 380, font=13)
# left panel
X0, W, BASE, TOP = 30, 285, 270, 75
fig.text(X0 + W / 2, 22, "Insect with a pupa (schematic)", size=14, weight="bold")
fig.line(X0, BASE, X0 + W, BASE)
fig.line(X0, BASE, X0, TOP - 25)
fig.text(X0 + 5, 48, "hormone level", anchor="start")
pulses = (0.2, 0.52, 0.84)
xs = [i / 100 for i in range(101)]
fig.path([(X0 + x * W, BASE - 125 * sum(exp(-((x - p) / 0.035) ** 2) for p in pulses)) for x in xs], RED, 2.2)
fig.path([(X0 + x * W, BASE - 12 - 145 / (1 + exp((x - 0.36) / 0.022))) for x in xs], BLUE, 2.4, "7 4")
fig.text(X0 + 0.42 * W, 102, "juvenile hormone", color=BLUE, anchor="start")
fig.text(X0 + 0.68 * W, 175, "ecdysone", color=RED)
for p, a, b in zip(pulses, ("larva to", "larva to", "pupa to"), ("larva", "pupa", "adult")):
    x = X0 + p * W
    fig.line(x, BASE, x, BASE + 8)
    fig.text(x, BASE + 25, a)
    fig.text(x, BASE + 42, b, weight="bold")
fig.arrow(X0 + 95, 340, X0 + 190, 340, INK, 1.4)
fig.text(X0 + W / 2, 360, "time")
# right panel: log concentration axis 0.1 to 20 nM
X1, W1 = 385, 255
lx = lambda c: X1 + W1 * log(c / 0.1) / log(200)
ly = lambda b: BASE - b * (BASE - TOP) / 10
fig.text(X1 + W1 / 2, 22, "Tadpole: limb and tail", size=14, weight="bold")
fig.line(X1, BASE, X1 + W1, BASE)
fig.line(X1, BASE, X1, TOP - 15)
fig.text(X1 + 5, 48, "hormone-bound receptors", anchor="start")
for b in (0, 5, 10):
    fig.line(X1 - 5, ly(b), X1, ly(b))
    fig.text(X1 - 9, ly(b) + 4, str(b), anchor="end")
for c in (0.1, 1, 10):
    fig.line(lx(c), BASE, lx(c), BASE + 5)
    fig.text(lx(c), BASE + 20, f"{c:g}")
fig.text(X1 + W1 / 2, BASE + 40, "hormone, T_3 equivalents (nM)")
cs = [0.1 * 200 ** (i / 70) for i in range(71)]
for r, col, dash in ((LIMB, GREEN, None), (TAIL, OCHRE, "7 4")):
    fig.path([(lx(c), ly(r * c / (K + c))) for c in cs], col, 2.4, dash)
    fig.circle(lx(crit(r)), ly(1), 4.5, fill=col, stroke=col)
fig.line(X1, ly(1), X1 + W1, ly(1), INK, 1.2, "2 4")
fig.text(lx(1.15), ly(1) - 8, "threshold")
fig.text(lx(2.4), ly(6.6), "hindlimb", color=GREEN, anchor="end")
fig.text(lx(6.7), ly(1) - 10, "tail", color=OCHRE)
for c, s in ((C54, "54"), (C62, "62")):
    fig.arrow(lx(c), 338, lx(c), 322, INK, 1.4)
    fig.text(lx(c), 354, f"stage {s}", anchor="middle")
fig.save(__file__)
if __name__ == "__main__":
    print("C54", C54, "C62", C62, "ratio", C62 / C54, "T4 ratio", 9.7 / 0.66)
    for n, r in (("limb", LIMB), ("tail", TAIL), ("half limb", 5)):
        print(n, "C*", crit(r), "fraction of rise", log(crit(r) / C54) / log(C62 / C54), "bound at 54", r * C54 / (K + C54), "bound 62", r * C62 / (K + C62))
