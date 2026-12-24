"""A -> I -> P for k2 = 20 k1 (first step rate-determining) and k2 = k1/20 (second step), solved numerically.

Used by content/physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN


def solve(k1, k2, tmax, n=70, sub=200):
    """Fourth-order Runge-Kutta for dA/dt = -k1 A, dI/dt = k1 A - k2 I; P = 1 - A - I."""
    def f(a, i):
        return -k1 * a, k1 * a - k2 * i
    a, i, out = 1.0, 0.0, [(0, 1.0, 0.0, 0.0)]
    for step in range(1, n + 1):  # output times (step/n)^2, denser at the start
        h = tmax * (2 * step - 1) / n ** 2 / sub
        for _ in range(sub):
            p1 = f(a, i)
            p2 = f(a + h / 2 * p1[0], i + h / 2 * p1[1])
            p3 = f(a + h / 2 * p2[0], i + h / 2 * p2[1])
            p4 = f(a + h * p3[0], i + h * p3[1])
            a += h / 6 * (p1[0] + 2 * p2[0] + 2 * p3[0] + p4[0])
            i += h / 6 * (p1[1] + 2 * p2[1] + 2 * p3[1] + p4[1])
        out.append((tmax * (step / n) ** 2, a, i, 1 - a - i))
    return out


Y0, Y1, TMAX = 320, 60, 4.0  # time in units of 1/k of the slow step
fig = Svg(660, 380)
for x0, x1, k1, k2, title in ((50, 310, 1, 20, "first step slow, k_2 = 20 k_1"),
                              (390, 650, 20, 1, "second step slow, k_1 = 20 k_2")):
    def px(t, c):
        return x0 + (x1 - x0) * t / TMAX, Y0 - (Y0 - Y1) * c
    fig.line(x0, Y0, x0, Y1)
    fig.line(x0, Y0, x1, Y0)
    for t in range(5):
        fig.line(px(t, 0)[0], Y0, px(t, 0)[0], Y0 + 5)
        fig.text(px(t, 0)[0], Y0 + 20, str(t), 13)
    for c in (0, 0.5, 1):
        fig.line(x0 - 5, px(0, c)[1], x0, px(0, c)[1])
        fig.text(x0 - 9, px(0, c)[1] + 5, f"{c:g}", 13, anchor="end")
    fig.text((x0 + x1) / 2, 22, title, weight="bold")
    fig.text((x0 + x1) / 2, 362, "time × k_1" if k1 == 1 else "time × k_2")
    data = solve(k1, k2, TMAX)
    for col, color, dash in ((1, RED, None), (2, GREEN, "3 4"), (3, BLUE, "9 5")):
        fig.path([px(r[0], r[col]) for r in data], color, 2.3, dash)
    print(title, "max I", max(r[2] for r in data), "at t=1", data[35])
    lab = ([(1.75, 0.27, "A", RED), (0.42, 0.075, "I", GREEN), (1.75, 0.73, "P", BLUE)] if k1 == 1 else
           [(0.2, 0.93, "A", RED), (1.75, 0.27, "I", GREEN), (1.75, 0.73, "P", BLUE)])
    for t, c, s, color in lab:
        fig.text(*px(t, c), s, 15, color, weight="bold")
fig.text(18, 46, "amount, as a fraction of the initial A", 13, anchor="start")
fig.save(__file__)
