"""Arms race dx/dt = a f(1-f) - k x, dy/dt = b f(1-f) - k y, f = 1/(1+exp(y-x)), x0 = 1, y0 = 0.
Left: traits for a = b = 0.10 with k = 0 and k = 0.005. Right: success f, also for b = 0.16, k = 0.
Used by evolutionary-biology/mechanisms-of-evolution/coevolution."""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE


def run(a, b, k, n=300, m=20):
    x, y, out = 1.0, 0.0, []
    for t in range(n + 1):
        f = 1 / (1 + exp(y - x))
        out.append((t, x, y, f))
        for _ in range(m):
            f = 1 / (1 + exp(y - x))
            u = f * (1 - f)
            x, y = x + (a * u - k * x) / m, y + (b * u - k * y) / m
    return out


free, cost, prey = run(.1, .1, 0), run(.1, .1, .005), run(.1, .16, 0)
if __name__ == "__main__":
    print(free[-1], cost[-1], prey[-1])
    s = Svg(660, 340)
    X = lambda t: 50 + 0.72 * t
    Y = lambda v: 275 - 28 * v
    U = lambda t: 400 + 0.75 * t
    V = lambda f: 275 - 205 * f
    s.text(160, 24, "Traits, equal rates", 14, weight="bold")
    s.text(515, 24, "Successful attacks", 14, weight="bold")
    for x0, x1, T in ((50, 270, X), (400, 630, U)):
        s.line(x0, 60, x0, 275)
        s.line(x0, 275, x1, 275)
        for t in (0, 100, 200, 300):
            s.line(T(t), 275, T(t), 280)
            s.text(T(t), 296, str(t), 13)
        s.text((x0 + x1) / 2, 322, "generations", 13)
    for v in (0, 2, 4, 6):
        s.line(45, Y(v), 50, Y(v))
        s.text(40, Y(v) + 4, str(v), 13, anchor="end")
    for v in (0, 0.25, 0.5, 0.75, 1):
        s.line(395, V(v), 400, V(v))
        s.text(390, V(v) + 4, f"{v:g}", 13, anchor="end")
    for d, dash in ((free, None), (cost, "7 4")):
        for i, col in ((1, RED), (2, BLUE)):
            s.path([(X(r[0]), Y(r[i])) for r in d[::5]], col, 2.2, dash)
    s.text(272, Y(free[-1][1]) + 5, "predator", 13, RED, "start")
    s.text(272, Y(free[-1][2]) + 5, "prey", 13, BLUE, "start")
    s.text(272, Y((cost[-1][1] + cost[-1][2]) / 2) + 5, "with costs", 13, INK, "start")
    for d, col, dash in ((free, INK, None), (cost, OCHRE, "7 4"), (prey, GREEN, "2 4")):
        s.path([(U(r[0]), V(r[3])) for r in d[::5]], col, 2.4, dash)
    s.text(625, V(free[-1][3]) - 9, "equal rates, no costs", 13, INK, "end")
    s.text(625, V(cost[-1][3]) + 21, "with costs", 13, OCHRE, "end")
    s.text(478, V(0.27), "prey faster", 13, GREEN, "end")
    s.save(__file__)
