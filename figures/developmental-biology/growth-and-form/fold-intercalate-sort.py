"""Three ways of shaping a tissue. (a) Apical constriction: 5 cells of width 7 and height 30 um become
wedges (3.5 apical, 10.5 basal) of equal area. (b) One neighbour exchange between four hexagonal cells.
(c) Computed sorting of 127 cells with two cadherin levels, 2 and 1: bond energy = product of the levels,
Metropolis swaps of neighbours. Used by developmental-biology/growth-and-form/morphogenesis.
"""
import random
import sys
from math import cos, exp, hypot, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 440, font=13)
for x, s in ((112, "a  Folding"), (330, "b  Changing neighbours"), (550, "c  Sorting")):
    fig.text(x, 22, s, size=14, weight="bold")

# (a)
K, HC = 3.5, 30
x0, top = 112 - 2.5 * 7 * K, 66
for i in range(5):
    fig.rect(x0 + i * 7 * K, top, 7 * K, HC * K, fill="#efe9df")
fig.line(x0, top, x0 + 35 * K, top, RED, 4)
fig.text(112, 56, "apical side", color=RED)
th, ra, rb = 7 / HC, 15 * K, 45 * K
cy = 262
P = lambda r, a: (112 + r * sin(a), cy + r * cos(a))
for i in range(5):
    a, b = (i - 2.5) * th, (i - 1.5) * th
    basal = [P(rb, a + (b - a) * k / 4) for k in range(5)]
    apical = [P(ra, b - (b - a) * k / 4) for k in range(5)]
    fig.path(basal + apical, INK, 1.5, fill="#efe9df", close=True)
fig.path([P(ra, (k / 10 - 0.5) * 5 * th) for k in range(11)], RED, 4)
fig.text(112, 250, "apical side halved", color=RED)

# (b)
S = 30
R3 = sqrt(3)


def hexagon(cx, cy, turn, name, fill):
    fig.path([(cx + S * cos(turn + k * pi / 3), cy + S * sin(turn + k * pi / 3)) for k in range(6)],
             INK, 1.6, fill=fill, close=True)
    fig.text(cx, cy + 5, name, size=15)


GREY = "#d8cfc0"
c1, c2 = 135, 340
for n, dx, dy, f in (("1", -R3 / 2, 0, "#ffffff"), ("2", R3 / 2, 0, "#ffffff"), ("3", 0, -1.5, GREY), ("4", 0, 1.5, GREY)):
    hexagon(330 + dx * S, c1 + dy * S, pi / 6, n, f)
fig.line(330, c1 - S / 2, 330, c1 + S / 2, RED, 5)
fig.text(330, 47, "this junction shrinks", color=RED)
for n, dx, dy, f in (("1", -1.5, 0, "#ffffff"), ("2", 1.5, 0, "#ffffff"), ("3", 0, -R3 / 2, GREY), ("4", 0, R3 / 2, GREY)):
    hexagon(330 + dx * S, c2 + dy * S, 0, n, f)
fig.line(330 - S / 2, c2, 330 + S / 2, c2, BLUE, 5)
fig.text(330, 272, "a new one grows", color=BLUE)
for x in (112, 330, 550):
    fig.arrow(x, 219, x, 235, INK, 2)

# (c)
random.seed(5)
N = 6
NB = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
sites = [(q, r) for q in range(-N, N + 1) for r in range(-N, N + 1) if abs(q + r) <= N]
levels = [2] * 63 + [1] * 64
random.shuffle(levels)
state = dict(zip(sites, levels))


def bond(p):
    return sum(state[p] * state.get((p[0] + a, p[1] + b), 0) for a, b in NB)


def stats():
    d = lambda p: hypot(p[0] + p[1] / 2, p[1] * R3 / 2)
    pairs = [(state[p], state[(p[0] + a, p[1] + b)]) for p in sites for a, b in NB[:3] if (p[0] + a, p[1] + b) in state]
    m = [sum(d(p) for p in sites if state[p] == v) / levels.count(v) for v in (2, 1)]
    return len(pairs), sum(a != b for a, b in pairs), m


def draw(cy):
    P = 14.2
    for v in (2, 1):
        d = "".join(f"M{550 + P * (q + r / 2):.0f},{cy + P * r * R3 / 2:.0f}h0" for q, r in sites if state[(q, r)] == v)
        for w, col in ((12, INK),) + (((9, "#ffffff"),) if v == 1 else ()):
            fig.raw(f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


draw(130)
before = stats()
for _ in range(600000):
    p = random.choice(sites)
    a, b = random.choice(NB)
    q = (p[0] + a, p[1] + b)
    if q in state and state[p] != state[q]:
        e0 = bond(p) + bond(q)
        state[p], state[q] = state[q], state[p]
        gain = bond(p) + bond(q) - e0
        if gain < 0 and random.random() > exp(gain / 0.8):
            state[p], state[q] = state[q], state[p]
draw(330)
after = stats()
fig.circle(476, 424, 5.5, fill=INK)
fig.text(486, 429, "more cadherin", anchor="start")
fig.circle(590, 424, 5.2, fill="#ffffff")
fig.text(600, 429, "less", anchor="start")
fig.save(__file__)
if __name__ == "__main__":
    print(before, after)
