"""Competition phase planes: weak competition (stable coexistence) and strong competition (saddle).

Used by content/ecology/species-interactions/interspecific-competition.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE


def rk4(f, y, h, n):
    out = [y]
    for _ in range(n):
        k1 = f(y)
        k2 = f([a + h / 2 * b for a, b in zip(y, k1)])
        k3 = f([a + h / 2 * b for a, b in zip(y, k2)])
        k4 = f([a + h * b for a, b in zip(y, k3)])
        y = [a + h / 6 * (p + 2 * q + 2 * s + t) for a, p, q, s, t in zip(y, k1, k2, k3, k4)]
        out.append(y)
    return out


K1, K2, R1, R2 = 100, 80, 0.5, 0.5


def comp(a, b):
    def f(y):
        n, m = y
        return [R1 * n * (1 - (n + a * m) / K1), R2 * m * (1 - (m + b * n) / K2)]
    return f


def panel(fig, x0, a, b, title, starts):
    X = lambda n: x0 + n * 250 / 170
    Y = lambda n: 280 - n * 220 / 180
    fig.text(x0 + 125, 22, title, weight="bold")
    fig.line(x0, 280, x0 + 255, 280); fig.line(x0, 280, x0, 55)
    for v in (0, 50, 100, 150):
        fig.line(X(v), 280, X(v), 284); fig.text(X(v), 298, str(v))
    for v in (50, 100, 150):
        fig.line(x0 - 4, Y(v), x0, Y(v)); fig.text(x0 - 7, Y(v) + 4, str(v), anchor="end")
    fig.text(x0 + 125, 318, "species 1, N_1"); fig.text(x0, 46, "species 2, N_2", anchor="start")
    fig.line(X(0), Y(K1 / a), X(K1), Y(0), BLUE, 2.4)
    fig.line(X(0), Y(K2), X(K2 / b), Y(0), RED, 2.4, "7 4")
    for s in starts:
        o = rk4(comp(a, b), list(s), 0.05, 1600)
        pts = [(X(p), Y(q)) for p, q in o[:200:10] + o[200::100]]
        fig.path(pts, INK, 1.2)
        (x1, y1), (x2, y2) = pts[5], pts[6]
        from math import atan2
        fig._head(x2, y2, atan2(y2 - y1, x2 - x1), INK, 9)
    d = 1 - a * b
    n, m = (K1 - a * K2) / d, (K2 - b * K1) / d
    if d > 0:
        fig.circle(X(n), Y(m), 5, fill=INK)
    else:
        fig.circle(X(n), Y(m), 5, fill="#fbf8f2")
        fig.circle(X(K1), Y(0), 5, fill=INK); fig.circle(X(0), Y(K2), 5, fill=INK)
    fig.line(x0 + 118, 66, x0 + 144, 66, BLUE, 2.4); fig.text(x0 + 150, 70, "dN_1/dt = 0", color=BLUE, anchor="start")
    fig.line(x0 + 118, 86, x0 + 144, 86, RED, 2.4, "7 4"); fig.text(x0 + 150, 90, "dN_2/dt = 0", color=RED, anchor="start")


def main():
    fig = Svg(660, 330, font=13)
    panel(fig, 50, 0.6, 0.5, "Weak competition", ((10, 8), (20, 120), (140, 60), (140, 8)))
    panel(fig, 385, 1.6, 1.4, "Strong competition", ((12, 5), (5, 12), (130, 80), (60, 110)))
    fig.save(__file__)


if __name__ == "__main__":
    main()
