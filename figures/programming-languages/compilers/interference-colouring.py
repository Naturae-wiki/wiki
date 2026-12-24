"""Live ranges of the seven-instruction example, its interference graph coloured with four registers,
and the graph after spilling r coloured with three. Liveness and colours are computed here.
Used by programming-languages/compilers/register-allocation."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, GREY, INK

TEXT = ["a = p + q", "b = p * q", "c = a + b", "d = a * c", "e = b + d", "f = c + e", "return f * r"]
CODE = [("a", "pq"), ("b", "pq"), ("c", "ab"), ("d", "ac"), ("e", "bd"), ("f", "ce"), ("", "fr")]
SPILLED = CODE[:-1] + [("R", ""), ("", "fR")]
FILL = {1: PALE["blue"], 2: PALE["ochre"], 3: PALE["green"], 4: PALE["red"]}


def points(code):
    live, out = set(), []
    for target, reads in reversed(code):
        live = (live - set(target)) | set(reads)
        out.append(set(live))
    return out[::-1]


def graph(code):
    g = {}
    for xs in points(code):
        for x in xs:
            g.setdefault(x, set()).update(xs - {x})
    return g


def colour(g, k):
    h, stack, reg = {x: set(n) for x, n in g.items()}, [], {}
    while h:
        x = min(x for x in h if len(h[x]) < k)
        for y in h.pop(x):
            h[y].remove(x)
        stack.append(x)
    for x in reversed(stack):
        reg[x] = min(set(range(1, k + 1)) - {reg[y] for y in g[x] if y in reg})
    return reg


d = Diagram(780, 660)
d.text(16, 18, "(a) Live ranges", bold=True, anchor="start")
pts = points(CODE)
Y, X, H = 62, 210, 34
for j, v in enumerate("pqrabcdef"):
    x = X + j * 44
    d.text(x, 34, v, bold=True)
    rows = [i for i, s in enumerate(pts) if v in s]
    start = Y + rows[0] * H - (H / 2 if v not in "pqr" else 12)
    d.box(x - 8, start, 16, Y + rows[-1] * H + 14 - start, fill=PALE["blue"], lw=1.2)
d.text(X + 9 * 44 + 30, 34, "live before it", bold=True, size=13)
for i, t in enumerate(TEXT):
    d.text(16, Y + i * H, f"{i + 1}  {t}", mono=True, anchor="start", size=14)
    d.text(X + 9 * 44 + 30, Y + i * H, len(pts[i]), size=14)


def show(cx, cy, code, k, pos):
    g = graph(code)
    reg = colour(g, k)
    P = {v: (cx + x, cy + y) for v, (x, y) in pos.items()}
    for v in g:
        for w in g[v]:
            if v < w:
                d.edge(P[v], P[w], r=19, color=GREY if "r" in (v, w) else INK, lw=1.2)
    for v in g:
        d.node(*P[v], ("r'" if v == "R" else v) + f" {reg[v]}", r=19, fill=FILL[reg[v]], bold=True, size=14)


strip = {"p": (0, 0), "q": (0, 110), "a": (70, 55), "b": (140, 130), "c": (200, 20), "d": (265, 110), "e": (315, 0)}
d.text(16, 325, "(b) Four registers", bold=True, anchor="start")
ring = {v: (165 + 140 * math.cos(math.radians(t)), 150 + 128 * math.sin(math.radians(t)))
        for v, t in zip("pqabcdef", (200, 155, 110, 65, 20, -25, -70, -115))}
ring["r"] = (165, 150)
show(20, 350, CODE, 4, ring)
d.text(410, 325, "(c) Three registers, after spilling r", bold=True, anchor="start")
show(430, 390, SPILLED, 3, strip | {"f": (110, 210), "R": (200, 210)})
d.save(__file__)
