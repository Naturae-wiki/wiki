"""Pyridine, pyrrole, furan and imidazole: lone pairs in the ring plane (lobes) and in the pi system (dots inside
the ring), with the net pi charge of each ring atom from a Hückel calculation done here.
Used by organic-chemistry/structure-of-organic-molecules/heterocyclic-compounds."""
import sys
from math import cos, hypot, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 440)


def charges(alpha, bond, electrons):
    """Net pi charges: levels alpha_i = alpha + h_i beta, beta_ij = k_ij beta. Subspace iteration for the 3 lowest levels."""
    n = len(alpha)
    m = [[0.0] * n for _ in range(n)]
    for i in range(n):
        m[i][i] = alpha[i] + 4
        j = (i + 1) % n
        m[i][j] = m[j][i] = bond[i]
    vecs = [[1.0] * n, [cos(2 * pi * i / n) + 0.1 for i in range(n)], [sin(2 * pi * i / n) + 0.05 * i for i in range(n)]]
    for _ in range(3000):
        vecs = [[sum(m[i][j] * v[j] for j in range(n)) for i in range(n)] for v in vecs]
        for a in range(3):
            for b in range(a):
                s = sum(x * y for x, y in zip(vecs[a], vecs[b]))
                vecs[a] = [x - s * y for x, y in zip(vecs[a], vecs[b])]
            d = hypot(*vecs[a])
            vecs[a] = [x / d for x in vecs[a]]
    return [electrons[i] - 2 * sum(v[i] ** 2 for v in vecs) for i in range(n)]


def panel(cx, cy, name, atoms, doubles, h, k, el, note):
    n, r = len(atoms), 46
    q = charges(h, k, el)
    ang = [-pi / 2 + 2 * pi * i / n for i in range(n)]
    p = [((cx + r * cos(a)), cy + r * sin(a)) for a in ang]
    ring = [(a if a in "NO" else "", (x - cx) / r, (cy - y) / r) for a, (x, y) in zip(atoms, p)]
    my = (min(a[2] for a in ring) + max(a[2] for a in ring)) / 2
    fig.molecule(ring, [(i, (i + 1) % n, 2 if i in doubles else 1) for i in range(n)], cx, cy - my * r, scale=r)
    for i, a in enumerate(ang):
        x, y = p[i]
        ux, uy = cos(a), sin(a)
        if el[i] == 2:                                  # pair in the p orbital, drawn inside the ring
            for s in (-4, 4):
                fig.circle(x - 17 * ux + s * uy, y - 17 * uy - s * ux, 2.6, RED, RED, 0.5)
        if atoms[i] in "NO" and (el[i] == 1 or atoms[i] == "O"):   # pair in the plane, pointing outward
            deg = a * 180 / pi
            lx, ly = x + 25 * ux, y + 25 * uy
            fig.raw(f'<ellipse cx="{lx:.1f}" cy="{ly:.1f}" rx="14" ry="8" transform="rotate({deg:.0f} {lx:.1f} {ly:.1f})" '
                    f'fill="#dbe6ee" stroke="{BLUE}" stroke-width="1.4"/>')
            for s in (-3.5, 3.5):
                fig.circle(lx + s * uy, ly - s * ux, 2, BLUE, BLUE, 0.5)
        if atoms[i] == "N" and el[i] == 2:
            fig.line(x, y - 10, x, y - 22)
            fig.text(x, y - 26, "H", 15)
        t = f"{q[i]:+.2f}".replace("-", "−").replace("−0.00", "0.00")
        if i == 0:
            fig.text(x + 13, y - 3, t, 13, anchor="start")
        elif atoms[i] == "N":
            fig.text(x + 13, y - 8, t, 13, anchor="start")
        else:
            fig.text(x + 10 * ux, y + 18 * uy + 5, t, 13, anchor="middle" if abs(ux) < 0.7 else "start" if ux > 0 else "end")
    fig.text(cx + 98, cy - 14, name, 15, weight="bold", anchor="start")
    for j, s in enumerate(note):
        fig.text(cx + 98, cy + 8 + 18 * j, s, 13, anchor="start")


C0 = [0, 0, 0, 0]
panel(92, 100, "Pyridine", "NCCCCC", {0, 2, 4}, [0.5, 0] + C0, [1] * 6, [1] * 6, ["N gives 1 electron", "pair in the plane"])
panel(420, 100, "Pyrrole", "NCCCC", {1, 3}, [1.5] + C0, [0.8, 1, 1, 1, 0.8], [2, 1, 1, 1, 1], ["N gives 2 electrons", "no pair in the plane"])
panel(92, 275, "Furan", "OCCCC", {1, 3}, [2] + C0, [0.8, 1, 1, 1, 0.8], [2, 1, 1, 1, 1], ["O gives 2 electrons", "one pair in the plane"])
panel(420, 275, "Imidazole", "NCNCC", {1, 3}, [1.5, 0, 0.5, 0, 0], [0.8, 1, 1, 1, 0.8], [2, 1, 1, 1, 1], ["NH gives 2, N gives 1", "one pair in the plane"])
fig.raw(f'<ellipse cx="60" cy="388" rx="14" ry="8" fill="#dbe6ee" stroke="{BLUE}" stroke-width="1.4"/>')
for s in (-3.5, 3.5):
    fig.circle(60, 388 + s, 2, BLUE, BLUE, 0.5)
    fig.circle(352 + s * 1.15, 388, 2.6, RED, RED, 0.5)
fig.text(82, 393, "pair in the ring plane, free for a proton", 13, anchor="start")
fig.text(366, 393, "pair in the π system, one of the six", 13, anchor="start")
fig.text(330, 424, "Numbers: net π charge in units of e (Hückel model).", 13, italic=True)
fig.save(__file__)
