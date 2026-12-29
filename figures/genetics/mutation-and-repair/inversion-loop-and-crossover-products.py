"""Pairing loop of an inversion heterozygote and the four chromatids after one crossover inside the
loop, for a paracentric and a pericentric inversion. The recombinant chromatids are computed by
following the strands. Used by genetics/mutation-and-repair/chromosomal-rearrangements.
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, PAPER

O = "o"  # centromere


def invert(chrom, i, j):
    return chrom[:i] + chrom[i:j][::-1] + chrom[j:]


def recombinants(normal, inverted, a, b):
    """Crossover between the neighbouring segments a and b (a before b on the normal chromosome)."""
    k, m = normal.index(a) + 1, inverted.index(b) + 1  # inverted reads ...b a...
    n = lambda s: [(x, 0) for x in s]
    v = lambda s: [(x, 1) for x in s]
    return n(normal[:k]) + v(inverted[:m][::-1]), n(normal[k:][::-1]) + v(inverted[m:])


fig = Svg(660, 470)


def loop(cx, cy, order, cross_angle):
    """Normal strand outside (blue), inverted strand inside (red, dashed)."""
    R, r, a0 = 62, 48, 0.42
    arc = lambda rad, s: [(cx + s * rad * sin(t), cy - rad * cos(t))
                          for t in [(-1 + 2 * i / 26) * (pi - a0) for i in range(27)]]
    y = cy + 74
    fig.path([(cx - 125, y)] + [(cx - 45, y)] + arc(R, 1) + [(cx + 45, y), (cx + 125, y)], BLUE, 2.6)
    fig.path([(cx - 125, y + 12), (cx - 32, y + 12)] + arc(r, -1) + [(cx + 32, y + 12), (cx + 125, y + 12)],
             RED, 2.6, dash="7 3")
    for s, t, rad in order:
        if t is None:
            px, py = cx + rad, y - 10
        else:
            px, py = cx + 79 * sin(t), cy - 79 * cos(t) + 5
        fig.text(px, py, s, 15, weight="bold")
    t = cross_angle
    p, q = (cx + 66 * sin(t), cy - 66 * cos(t)), (cx + 44 * sin(t), cy - 44 * cos(t))
    fig.line(*p, *q, INK, 5)


def strip(x, y, segs):
    """One rectangle and one spaced-out text per run of segments of the same origin."""
    runs = []
    for k, (s, origin) in enumerate(segs):
        if s == O:
            fig.circle(x + 24 * k + 12, y + 11, 8, fill=INK)
        elif runs and runs[-1][1] == origin and runs[-1][0] + len(runs[-1][2]) == k:
            runs[-1][2] += s
        else:
            runs.append([k, origin, s])
    for k, origin, s in runs:
        fig.rect(x + 24 * k, y, 24 * len(s), 22, fill=RED if origin else PAPER, stroke=RED if origin else BLUE)
        xs = " ".join(str(x + 24 * (k + m) + 12) for m in range(len(s)))
        fig.raw(f'<text x="{xs}" y="{y + 16}" font-size="14" fill="{PAPER if origin else INK}" '
                f'text-anchor="middle" font-weight="bold">{s}</text>')


def panel(y, title, normal, inverted, a, b, notes):
    fig.text(14, y, title, 15, anchor="start", weight="bold")
    r1, r2 = recombinants(normal, inverted, a, b)
    rows = [[(s, 0) for s in normal], r1, r2, [(s, 1) for s in inverted]]
    for k, (segs, note) in enumerate(zip(rows, notes)):
        yy = y + 22 + 42 * k
        strip(290, yy, segs)
        fig.text(290 + 24 * len(segs) + 8, yy + 16, note, 13, anchor="start")
    return ["".join(s for s, _ in r) for r in (r1, r2)]


para, peri = O + "ABCDEF", "ABC" + O + "DEF"
ip, iq = invert(para, 3, 6), invert(peri, 1, 5)
assert ip == O + "ABEDCF" and iq == "AD" + O + "CBEF"
res = panel(26, "Paracentric: centromere outside the loop", para, ip, "C", "D",
            ["normal", "2 centromeres, no F", "no centromere", "inverted, balanced"])
assert res == [O + "ABCDEBA" + O, "FEDCF"]
loop(140, 124, [("C", -1.6, 0), ("D", 0, 0), ("E", 1.6, 0), ("B", None, -88), ("F", None, 108), ("A", None, -112)], -0.8)
fig.circle(15, 204, 8, fill=INK)
fig.line(14, 236, 646, 236, width=0.8, dash="3 4")
res = panel(262, "Pericentric: centromere inside the loop", peri, iq, "B", "C",
            ["normal", "A twice, no E, F", "E, F twice, no A", "inverted, balanced"])
assert res == ["ABC" + O + "DA", "FED" + O + "CBEF"]
loop(140, 352, [("B", -1.9, 0), ("C", -0.6, 0), ("D", 1.7, 0), ("A", None, -95), ("E", None, 88), ("F", None, 112)], -1.25)
fig.circle(140 + 62 * sin(0.6), 352 - 62 * cos(0.6), 6, fill=INK)
fig.circle(140 + 48 * sin(0.6), 352 - 48 * cos(0.6), 6, fill=INK)
fig.save(__file__)
