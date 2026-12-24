"""Weights of three light quarks, and how 27 states split into flavor SU(3) multiplets.

Left: the ten possible weights (I3, Y) of three quarks from (u, d, s), with the number of ordered
products q1 q2 q3 at each weight. Right: the same states sorted into 10 + 8 + 8 + 1; ringed dots
hold two states. The script checks that the multiplicities add up.
Used by content/particle-physics/symmetries/flavor-su3.md.
Run: python figures/particle-physics/symmetries/three-quark-weights.py
"""
from collections import Counter
from itertools import product
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 330
# weights stored as (2 I3, Y) in integers
Q = {"u": (1, 1), "d": (-1, 1), "s": (0, -2)}  # (2 I3, 3 Y)
count, content = Counter(), {}
for q in product("uds", repeat=3):
    w = (sum(Q[a][0] for a in q), sum(Q[a][1] for a in q) // 3)
    count[w] += 1
    content[w] = "".join(sorted(q, key="uds".index))
DEC = {w: 1 for w in count}
OCT = {w: 1 for w in count if count[w] == 3} | {(0, 0): 2}
SING = {(0, 0): 1}
assert sum(count.values()) == 27 and sum(OCT.values()) == 8
assert all(count[w] == DEC[w] + 2 * OCT.get(w, 0) + SING.get(w, 0) for w in count)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def t(x, y, s, size=12, anchor="middle", fill=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
               f'fill="{fill}"{extra}>{s}</text>')


# left: all 27 products
X0, YR, SX, SY = 196, 110, 42, 62


def pos(w):
    return X0 + SX * w[0], YR - SY * w[1]


t(X0, 14, "27 products of three quarks", 13)
out.append(f'<path d="M{X0 - 150} 285H{X0 + 145}M42 {YR - 75}V285" stroke="{INK}" fill="none"/>')
for i in range(-3, 4):
    out.append(f'<path d="M{X0 + SX * i} 285v4" stroke="{INK}"/>')
    t(X0 + SX * i, 302, {-3: "−3/2", -2: "−1", -1: "−1/2", 0: "0", 1: "1/2", 2: "1", 3: "3/2"}[i], 11)
t(X0, 321, 'isospin component <tspan font-style="italic">I</tspan>₃')
for y in (1, 0, -1, -2):
    out.append(f'<path d="M42 {YR - SY * y}h-4" stroke="{INK}"/>')
    t(34, YR - SY * y + 4, str(y).replace("-", "−"), 11, "end")
t(0, 0, 'hypercharge <tspan font-style="italic">Y</tspan>',
  extra=f' transform="translate(13 {YR + 45}) rotate(-90)"')
a, b, c = pos((-3, 1)), pos((3, 1)), pos((0, -2))
out.append(f'<path d="M{a[0]} {a[1]}H{b[0]}L{c[0]} {c[1]}Z" fill="none" stroke="{INK}" '
           f'stroke-opacity=".45"/>')
for w, n in count.items():
    x, y = pos(w)
    out.append(f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    t(x, y + 4.5, str(n), 13)
    t(x, y - 16, content[w], 11, fill=BLUE)
t(366, 170, "=", 26)


def small(cx, cy, mult, color, dash, name, note):
    """A small weight diagram centred on weight (0, 0) at (cx, cy)."""
    f = lambda w: (cx + 17 * w[0], cy - 27 * w[1])
    outer = [w for w in mult if count[w] == 1] or [w for w in
             [(-1, 1), (1, 1), (2, 0), (1, -1), (-1, -1), (-2, 0)] if w in mult]
    if len(outer) > 1:
        pts = " ".join("%d,%d" % f(w) for w in outer)
        out.append(f'<polygon points="{pts}" fill="none" stroke="{color}" stroke-width="1.5"{dash}/>')
    for w, n in mult.items():
        x, y = f(w)
        out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{color}"/>')
        if n == 2:
            out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{color}" stroke-width="1.5"/>')
    t(cx, cy - 40, name, 13, fill=color)
    t(cx, cy + (72 if len(outer) == 3 else 46), note, 11)


small(460, 72, DEC, RED, "", "decuplet, 10", "symmetric")
small(600, 72, SING, INK, "", "singlet, 1", "antisymmetric")
small(460, 226, OCT, BLUE, ' stroke-dasharray="6 3"', "octet, 8", "mixed symmetry")
small(600, 226, OCT, BLUE, ' stroke-dasharray="6 3"', "octet, 8", "mixed symmetry")
t(530, 76, "+", 20)
t(530, 232, "+", 20)
t(395, 232, "+", 20)
t(530, 308, "ringed dot: two states at the same weight", 11)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
