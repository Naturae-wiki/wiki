"""The three symmetry-adapted combinations of the hydrogen 1s orbitals of ammonia, seen along the threefold axis,
and the nitrogen orbitals each can combine with. Circle areas are the squared coefficients, obtained here with the
projection operator of C3v. Used by content/physical-chemistry/quantum-chemistry/molecular-symmetry-in-chemistry.md"""
import sys
from math import cos, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

# the six operations as permutations of hydrogens 0, 1, 2, with the characters of A1 and E
OPS = [((0, 1, 2), 1, 2), ((1, 2, 0), 1, -1), ((2, 0, 1), 1, -1), ((0, 2, 1), 1, 0), ((2, 1, 0), 1, 0), ((1, 0, 2), 1, 0)]


def project(v, which):
    out = [0, 0, 0]
    for op in OPS:
        for j in range(3):
            out[op[0][j]] += op[which] * v[j]
    n = sqrt(sum(c * c for c in out))
    return [c / n for c in out]


COMB = [(project((1, 0, 0), 1), "A_1", "(h_1 + h_2 + h_3)/√3", "with 2s and 2p_z"),
        (project((1, 0, 0), 2), "E", "(2h_1 − h_2 − h_3)/√6", "with 2p_x"),
        (project((0, 1, -1), 2), "E", "(h_2 − h_3)/√2", "with 2p_y")]
fig = Svg(660, 268)
ANG = (0, 2 * pi / 3, 4 * pi / 3)
for k, (c, irrep, f, n) in enumerate(COMB):
    x, y = 105 + 220 * k, 118
    fig.text(x - 88, 34, irrep, 17, RED, "start", weight="bold")
    for j, a in enumerate(ANG):
        px, py = x + 58 * cos(a), y - 58 * sin(a)
        fig.line(x, y, px, py, INK, 1.4)
        if abs(c[j]) > 1e-9:
            r = 30 * abs(c[j])
            fig.circle(px, py, r, BLUE if c[j] > 0 else "#fbf8f2", BLUE, 1.8)
        else:
            r = 0
            fig.circle(px, py, 2.5, INK, INK)
        fig.text(px + (r + 14) * cos(a), py - (r + 13) * sin(a) + 5, f"h_{j + 1}", 14)
    fig.circle(x, y, 10, "#fbf8f2", INK, 1.4)
    fig.text(x, y + 5, "N", 14)
    fig.text(x, 226, f, 15)
    fig.text(x, 252, n, 14)
fig.save(__file__)
