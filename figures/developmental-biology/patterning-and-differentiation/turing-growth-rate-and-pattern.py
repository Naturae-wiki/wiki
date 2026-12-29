"""Activator-inhibitor model u_t = u^2/v - b u + Du u_xx, v_t = u^2 - v + Dv v_xx (time in inhibitor
lifetimes, 1000 s; b = 0.5; Du = 0.1 um^2/s, so the unit of length is 10 um).
Left: growth rate of a wave against its wavelength for Dv/Du = 9, 11.66 (threshold) and 20.
Right: 1D simulation at ratio 20 on 400 um with closed ends, from 1% noise to regular peaks.
Used by developmental-biology/patterning-and-differentiation/turing-patterns.
"""
import random
import sys
from math import pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

B, LU, HOUR = 0.5, 10.0, 3.6          # HOUR in units of 1000 s


def growth(lam, d):
    """Largest real part of the eigenvalues, per hour, at wavelength lam in um."""
    q = (2 * pi * LU / lam) ** 2
    tr = B - 1 - (1 + d) * q
    det = B - (d * B - 1) * q + d * q * q
    disc = tr * tr / 4 - det
    return (tr / 2 + (sqrt(disc) if disc > 0 else 0)) * HOUR


def simulate(length, hours, d=20.0, n=100, seed=3):
    """Explicit finite differences; hours is a list of times to record. Returns activator / u0."""
    random.seed(seed)
    h = length / LU / n
    dt = 0.2 * h * h / d
    u = [(1 + 0.01 * random.uniform(-1, 1)) / B for _ in range(n)]
    v = [1 / B ** 2] * n
    out, t = [], 0.0
    for goal in hours:
        while t < goal * HOUR:
            uu, vv = [u[0]] + u + [u[-1]], [v[0]] + v + [v[-1]]
            r = 1 / (h * h)
            u, v = ([x + dt * (x * x / y - B * x + r * (uu[i] - 2 * x + uu[i + 2])) for i, (x, y) in enumerate(zip(u, v))],
                    [y + dt * (x * x - y + d * r * (vv[i] - 2 * y + vv[i + 2])) for i, (x, y) in enumerate(zip(u, v))])
            t += dt
        out.append([x * B for x in u])
    return out


def peaks(p):
    q = [-1] + p + [-1]
    return [i - 1 for i in range(1, len(q) - 1) if q[i] > q[i - 1] and q[i] >= q[i + 1] and q[i] > 1]


if __name__ == "__main__":
    fig = Svg(660, 370, font=13)
    BASE, H, W = 290, 220, 255
    A, C = 52, 375
    fig.text(A + W / 2, 24, "Which waves grow?", size=14, weight="bold")
    Y = lambda g: 170 - g * 180
    X = lambda lam: A + (lam - 40) * W / 260
    fig.line(A, 62, A, BASE)
    fig.line(A, Y(0), A + W, Y(0), INK, 1.2)
    fig.line(A, BASE, A + W, BASE)
    for g in (-0.6, -0.4, -0.2, 0, 0.2, 0.4):
        fig.line(A - 5, Y(g), A, Y(g))
        fig.text(A - 8, Y(g) + 4, f"{g:g}".replace("-", "−"), anchor="end")
    for lam in (50, 100, 150, 200, 250, 300):
        fig.line(X(lam), BASE, X(lam), BASE + 5)
        fig.text(X(lam), BASE + 20, str(lam))
    fig.text(A + W / 2, BASE + 41, "wavelength (µm)")
    fig.text(A + 6, 56, "growth rate (per hour)", anchor="start")
    dc = (1 + sqrt(2)) ** 2 / B
    for d, col, dash in ((20, BLUE, None), (dc, OCHRE, "10 3 2 3"), (9, RED, "6 4")):
        pts = [(X(l), Y(growth(l, d))) for l in [40 + 260 * i / 78 for i in range(79)] if growth(l, d) > -0.66]
        fig.path(pts, col, 2.3, dash)
        best = max((growth(l / 10, d), l / 10) for l in range(400, 3000))
        print("ratio", round(d, 2), "fastest wave", best, "band", [l for l in range(40, 400) if growth(l, d) > 0][:: 999] or None,
              max([l for l in range(40, 400) if growth(l, d) > 0], default=None))
        if d == 20:
            fig.circle(X(best[1]), Y(best[0]), 4, fill=col, stroke=col)
    for y, s, col, dash in ((72, "ratio 20", BLUE, None), (93, "ratio 11.7", OCHRE, "10 3 2 3"), (114, "ratio 9", RED, "6 4")):
        fig.line(A + 164, y - 4, A + 192, y - 4, col, 2.3, dash)
        fig.text(A + 198, y, s, color=col, anchor="start")

    runs = simulate(400, [0, 16, 100])
    top = max(runs[-1])
    print("max/min of final", top, min(runs[-1]), "peaks um", [round((i + .5) * 4) for i in peaks(runs[-1])],
          "16 h range", min(runs[1]), max(runs[1]))
    fig.text(C + W / 2, 24, "A pattern from noise (ratio 20)", size=14, weight="bold")
    Z = lambda u: BASE - u * H / 2
    fig.line(C, 62, C, BASE)
    fig.line(C, BASE, C + W, BASE)
    for u in (0, 0.5, 1, 1.5, 2):
        fig.line(C - 5, Z(u), C, Z(u))
        fig.text(C - 9, Z(u) + 4, f"{u:g}", anchor="end")
    for x in range(0, 401, 100):
        fig.line(C + x * W / 400, BASE, C + x * W / 400, BASE + 5)
        fig.text(C + x * W / 400, BASE + 20, str(x))
    fig.text(C + W / 2, BASE + 41, "position (µm)")
    fig.text(C + 6, 56, "activator / uniform value", anchor="start")
    for run, col, dash in ((runs[0], INK, "2 4"), (runs[1], OCHRE, "6 4"), (runs[2], BLUE, None)):
        fig.path([(C + (i + 0.5) * W / 100, Z(run[i])) for i in range(100)], col, 2.2, dash)
    fig.text(C + W / 2, 358, "dotted: start; dashed: 16 h; solid: 100 h")
    fig.save(__file__)
    for L in (200, 800):
        print(L, "peaks", [round((i + .5) * L / 100) for i in peaks(simulate(L, [100])[0])])
