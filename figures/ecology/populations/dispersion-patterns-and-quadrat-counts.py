"""Three simulated dispersion patterns with the same density, and their quadrat counts against Poisson.

196 points in a square cut into 10 x 10 quadrats: clumped (20 parents, Gaussian scatter),
random (uniform independent points), uniform (jittered 14 x 14 lattice). Below each map, the number
of quadrats holding k individuals (bars) and the Poisson expectation with the same mean (circles).
Used by content/ecology/populations/population-density-and-dispersion.md.
"""
import random
import sys
from math import exp, factorial
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

N, KMAX = 196, 8
rng = random.Random(1)


def clumped():
    parents = [(rng.random(), rng.random()) for _ in range(20)]
    pts = []
    while len(pts) < N:
        cx, cy = rng.choice(parents)
        x, y = rng.gauss(cx, 0.04), rng.gauss(cy, 0.04)
        if 0 <= x < 1 and 0 <= y < 1:
            pts.append((x, y))
    return pts


def uniform():
    return [((i + 0.5 + rng.uniform(-0.22, 0.22)) / 14, (j + 0.5 + rng.uniform(-0.22, 0.22)) / 14)
            for i in range(14) for j in range(14)]


def counts(pts, m=10):
    c = [0] * (m * m)
    for x, y in pts:
        c[int(y * m) * m + int(x * m)] += 1
    return c


def index(c):
    mean = sum(c) / len(c)
    return sum((v - mean) ** 2 for v in c) / (len(c) - 1) / mean


if __name__ == "__main__":
    fig = Svg(660, 440, font=13)
    S, top, base, high = 186, 34, 392, 120
    panels = [("Clumped", clumped(), RED),
              ("Random", [(rng.random(), rng.random()) for _ in range(N)], BLUE),
              ("Uniform", uniform(), GREEN)]
    for p, (name, pts, col) in enumerate(panels):
        x0 = 44 + p * 208
        c = counts(pts)
        print(name, [round(index(counts(pts, m)), 2) for m in (4, 5, 10, 20, 40)],
              [c.count(k) for k in range(max(c) + 1)])
        fig.text(x0 + S / 2, 22, f"{name}: variance/mean = {index(c):.2f}", weight="bold")
        g = "".join(f"M{x0 + i * S / 10:.1f},{top}v{S}M{x0},{top + i * S / 10:.1f}h{S}" for i in range(1, 10))
        fig.raw(f'<path d="{g}" stroke="#d8d0c2" stroke-width="0.8"/>')
        fig.rect(x0, top, S, S)
        d, px, py = "", 0, 0  # dots as zero-length strokes, in relative steps to keep the file small
        for x, y in sorted((round(x0 + x * S), round(top + y * S)) for x, y in pts):
            d += f"m{x - px} {y - py}h0".replace(" -", "-")
            px, py = x, y
        fig.raw(f'<path d="{d}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')
        w, rings, bars = S / (KMAX + 1), "", ""
        for k in range(KMAX + 1):
            n = c.count(k) if k < KMAX else sum(v >= KMAX for v in c)
            e = 1.96 ** k * exp(-1.96) / factorial(k)
            if k == KMAX:
                e = 1 - sum(1.96 ** j * exp(-1.96) / factorial(j) for j in range(KMAX))
            h = n * high / 60
            if n:
                bars += f"M{x0 + k * w + 3:.0f} {base}v{-h:.1f}h{w - 6:.0f}v{h:.1f}z"
            rings += f"M{x0 + (k + 0.5) * w - 3:.0f} {base - 100 * e * high / 60:.0f}a3 3 0 1 0 6 0a3 3 0 1 0-6 0"
            fig.text(x0 + (k + 0.5) * w, base + 17, str(k) if k < KMAX else "8+")
        fig.raw(f'<path d="{bars}" fill="{col}"/>')
        fig.raw(f'<path d="{rings}" fill="#fbf8f2" stroke="{INK}" stroke-width="1.5"/>')
        fig.line(x0, base, x0 + S, base)
        fig.line(x0, base, x0, base - high)
        for t in (0, 30, 60):
            fig.line(x0 - 4, base - t * high / 60, x0, base - t * high / 60)
            if p == 0:
                fig.text(x0 - 7, base - t * high / 60 + 4, str(t), anchor="end")
    fig.text(44 + S / 2, 256, "number of quadrats")
    fig.text(330, 431, "individuals in a quadrat (bars: counted; open circles: Poisson with the same mean)")
    fig.save(__file__)
