"""Dynamic instability of a microtubule: capped growing end, uncapped shrinking end, and a simulated length history.

Two-state model (growth 12 um/min, shrinkage 18 um/min, catastrophe 1.5 /min, rescue 0.6 /min), regrowth at once
from the centrosome when the length reaches zero; the dashed line is the steady-state mean of the model.
Used by content/cell-biology/trafficking-and-cytoskeleton/microtubules.md
"""
import random
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

VG, VS, FC, FR = 12.0, 18.0, 1.5, 0.6
MEAN = VG * VS / (VS * FC - VG * FR)


def history(t_end, seed):
    rng, t, L, grow, pts, area = random.Random(seed), 0.0, 0.0, True, [(0, 0)], 0.0
    while t < t_end:
        dt = rng.expovariate(FC if grow else FR)
        if not grow and L - VS * dt <= 0:
            dt, new = L / VS, 0.0
        else:
            new = L + (VG if grow else -VS) * dt
        if t + dt > t_end:
            new, dt = L + (new - L) * (t_end - t) / dt, t_end - t
        area += dt * (L + new) / 2
        t, L, grow = t + dt, new, not grow
        pts.append((t, L))
    return pts, area / t_end


if __name__ == "__main__":
    print("model mean", MEAN, "simulated mean", history(400000, 1)[1])
    f = Svg(660, 500, 14)
    W, H = 26, 13

    def dimer(x, y, a, gtp):
        c, s = cos(a), sin(a)
        p = [(x + u * c - v * s, y + u * s + v * c) for u, v in ((0, 0), (W - 2, 0), (W - 2, H), (0, H))]
        f.path(p, BLUE if gtp else INK, 1.2, fill=BLUE if gtp else "#e9dfcc", close=True)

    f.text(160, 24, "Growing: GTP cap in place", weight="bold")
    f.text(440, 24, "Shrinking: cap lost", weight="bold")
    for r in range(3):
        for i in range(7 + r % 2):
            dimer(40 + i * W, 62 + r * (H + 2), 0, i >= 5)
    f.arrow(300, 83, 258, 83, BLUE)
    f.text(284, 70, "GTP-tubulin", 13, BLUE)
    for r in range(3):
        for i in range(5):
            dimer(385 + i * W, 62 + r * (H + 2), 0, False)
        if r != 1:
            sg = -1 if r == 0 else 1
            x, y, a = 385 + 5 * W, 62 + r * (H + 2), 0
            for k in range(2):
                a += sg * 0.42
                dimer(x, y, a, False)
                x, y = x + W * cos(a), y + W * sin(a)
    f.arrow(565, 83, 610, 83, RED)
    f.text(604, 104, "GDP-tubulin", 13, RED)
    f.text(20, 88, "–", 18)
    f.text(365, 88, "–", 18)
    f.text(130, 130, "GDP lattice", 13)
    f.text(210, 130, "cap", 13, BLUE)
    f.text(450, 130, "GDP lattice", 13)
    f.text(330, 160, "Three of the 13 protofilaments, cut open; one box = one αβ dimer", 13)

    X0, Y0, PW, PH, T, LM = 70, 450, 560, 260, 20, 40
    pts, _ = history(T, 5)
    X = lambda t: X0 + PW * t / T
    Y = lambda L: Y0 - PH * L / LM
    f.line(X0, Y0, X0 + PW, Y0)
    f.line(X0, Y0, X0, Y0 - PH)
    for t in range(0, T + 1, 5):
        f.line(X(t), Y0, X(t), Y0 + 5)
        f.text(X(t), Y0 + 20, str(t), 13)
    for L in range(0, LM + 1, 10):
        f.line(X0 - 5, Y(L), X0, Y(L))
        f.text(X0 - 9, Y(L) + 5, str(L), 13, anchor="end")
    f.text(X0 + PW / 2, Y0 + 40, "time (min)")
    f.raw(f'<text transform="translate(26,{Y0 - PH / 2}) rotate(-90)" font-size="14" fill="{INK}" text-anchor="middle">length (µm)</text>')
    f.line(X0, Y(MEAN), X0 + PW, Y(MEAN), RED, 1.4, "6 5")
    f.path([(X(t), Y(L)) for t, L in pts], BLUE, 2)
    f.text(X0 + PW, 206, f"dashed: mean length of the model, {MEAN:.1f} µm", 13, RED, "end")
    f.text(X0 + 14, 206, "one simulated microtubule", 13, BLUE, "start")
    print(max(L for _, L in pts), len(pts))
    f.save(__file__)
