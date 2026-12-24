"""Cyclin-Cdk complexes through the cycle, and the mitotic switch as a computed model.

Top: schematic of the phases (not to scale) with the periods in which each complex is active in
mammalian cells and the three main checkpoints. Bottom: model of cyclin B-Cdk1 with total c and active part a
(units: half-saturation of the feedback), h = a^4/(1+a^4):
  activation rate constant (Cdc25)   D = 0.2 + 0.8 h
  inhibition rate constant (Wee1)    W = 1 - 0.8 h
Right: steady states c = 6a/(1+4h), and with Cdc25 halved c = a(1 + 2W/D).
Left: the same model with constant cyclin synthesis (0.1/min) and delayed cyclin destruction x:
  dc/dt = 0.1 - (0.005+x)c,  da/dt = 3[D(c-a) - W a] - (0.005+x)a,
  dx/dt = [a^6/(1.2^6+a^6) - x]/(3 min)
Used by content/cell-biology/cell-division/control-of-the-cell-cycle.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

GREY = "#a39a8c"


def total(a, wee=1.0):
    h = a ** 4 / (1 + a ** 4)
    return a * (1 + wee * (1 - 0.8 * h) / (0.2 + 0.8 * h))


def turns(wee):
    A = [i / 5000 for i in range(1, 25000)]
    C = [total(a, wee) for a in A]
    return [(A[i], C[i]) for i in range(1, len(C) - 1) if (C[i] - C[i - 1]) * (C[i + 1] - C[i]) < 0]


def roots(c, wee=1.0):
    A = [i / 5000 for i in range(1, 25000)]
    return [A[i] for i in range(1, len(A)) if (total(A[i - 1], wee) - c) * (total(A[i], wee) - c) <= 0]


(a_on, c_on), (a_off, c_off) = turns(1)
print("on", a_on, c_on, "jumps to", roots(c_on)[-1], "| off", a_off, c_off, "falls to", roots(c_off)[0])
print("Cdc25 halved:", turns(2), "| states at c = 2.2:", roots(2.2))

# time course
dt, c, a, x, course = 0.01, 0.0, 0.0, 0.0, []
for i in range(14000):
    h, kd = a ** 4 / (1 + a ** 4), 0.005 + x
    da = 3 * ((0.2 + 0.8 * h) * (c - a) - (1 - 0.8 * h) * a) - kd * a
    dc, dx = 0.1 - kd * c, (a ** 6 / (1.2 ** 6 + a ** 6) - x) / 3
    a, c, x = a + da * dt, c + dc * dt, x + dx * dt
    course.append((i * dt, c, a))
peaks = [course[i][0] for i in range(1, len(course) - 1) if course[i - 1][2] < course[i][2] >= course[i + 1][2]]
print("peaks of active Cdk1 at", peaks)

fig = Svg(660, 500, font=13)
# top: phases
bounds = {"G1": (100, 290), "S": (290, 440), "G2": (440, 540), "M": (540, 640)}
for k, (name, (x0, x1)) in enumerate(bounds.items()):
    fig.rect(x0, 40, x1 - x0, 26, fill=("#eee7da" if k % 2 else "none"))
    fig.text((x0 + x1) / 2, 58, name, weight="bold")
bars = [("D–Cdk4/6", 130, 330, OCHRE), ("E–Cdk2", 245, 330, GREEN), ("A–Cdk2/1", 300, 560, BLUE), ("B–Cdk1", 535, 600, RED)]
for k, (name, x0, x1, col) in enumerate(bars):
    y = 80 + 24 * k
    fig.text(12, y + 13, name, anchor="start", color=col, weight="bold")
    fig.rect(x0, y, x1 - x0, 17, fill=col, stroke=col, rx=6)
for x0, name in ((258, "G1 checkpoint"), (532, "G2/M"), (597, "spindle")):
    fig.text(x0, 18, name, color=RED)
    fig.arrow(x0, 23, x0, 38, RED)


def axes(X0, X1, Y0, Y1, xmax, ymax, xt, yt):
    X = lambda v: X0 + v / xmax * (X1 - X0)
    Y = lambda v: Y0 + v / ymax * (Y1 - Y0)
    fig.line(X0, Y0, X1, Y0)
    fig.line(X0, Y0, X0, Y1)
    for v in xt:
        fig.line(X(v), Y0, X(v), Y0 + 4)
        fig.text(X(v), Y0 + 19, f"{v:g}")
    for v in yt:
        fig.line(X0 - 4, Y(v), X0, Y(v))
        fig.text(X0 - 8, Y(v) + 4.5, f"{v:g}", anchor="end")
    return X, Y


# bottom left: oscillation
X, Y = axes(40, 310, 455, 235, 140, 3.4, (0, 40, 80, 120), (0, 1, 2, 3))
fig.text(175, 206, "Oscillation (model)", 14, weight="bold")
pts = [(X(t), Y(v)) for t, v, _ in course[::300]]
fig.path(pts, BLUE, 2, "7 4")
sharp, last = [], None
for t, _, v in course:
    if last is None or abs(v - last[1]) > 0.12 or t - last[0] > 4:
        sharp.append((X(t), Y(v)))
        last = (t, v)
fig.path(sharp, RED, 2.2)
fig.text(175, 491, "time (min)")
fig.line(50, 232, 76, 232, BLUE, 2, "7 4")
fig.text(81, 236, "total cyclin B–Cdk1", anchor="start", color=BLUE)
fig.line(222, 232, 246, 232, RED, 2.2)
fig.text(251, 236, "active", anchor="start", color=RED)

# bottom right: hysteresis
X, Y = axes(385, 645, 455, 235, 4.5, 3.4, (0, 1, 2, 3, 4), (0, 1, 2, 3))
fig.text(515, 206, "Two thresholds", 14, weight="bold")
fig.text(515, 491, "total cyclin B–Cdk1")
fig.text(352, 345, "active", color=RED)


def branch(wee, a0, a1, n, col, width, dash):
    p = [(total(a0 + (a1 - a0) * i / n, wee), a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    fig.path([(X(u), Y(v)) for u, v in p if u <= 4.5 and v <= 3.4], col, width, dash)


(b_on, d_on), (b_off, d_off) = turns(2)
branch(2, 0, b_on, 12, GREY, 2.4, None)
branch(2, b_on, b_off, 24, GREY, 2, "3 4")
branch(2, b_off, 3.4, 24, GREY, 2.4, None)
branch(1, 0, a_on, 12, INK, 2.4, None)
branch(1, a_on, a_off, 24, INK, 1.8, "3 4")
branch(1, a_off, 3.4, 24, INK, 2.4, None)
fig.arrow(X(c_on), Y(a_on) - 4, X(c_on), Y(roots(c_on)[-1]) + 4, RED, 2)
fig.arrow(X(c_off), Y(a_off) + 4, X(c_off), Y(roots(c_off)[0]) - 4, BLUE, 2)
fig.text(X(c_on) - 6, Y(1.22), "on", anchor="end", color=RED)
fig.text(X(c_off) - 7, Y(0.8), "off", anchor="end", color=BLUE)
fig.text(X(4.5), Y(1.3), "Cdc25 halved", anchor="end", color="#6f675c")
fig.save(__file__)
