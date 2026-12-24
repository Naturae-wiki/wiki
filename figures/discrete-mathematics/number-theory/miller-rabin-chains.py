"""Top: chains a^d, a^(2d), ... modulo 41 and 561. Bottom: share of Fermat liars and strong liars
among the bases 1..n-1 for six odd composite numbers. Everything is computed.
Used by discrete-mathematics/number-theory/primality-testing."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE


def chain(a, n):
    e, s = n - 1, 0
    while e % 2 == 0:
        e, s = e // 2, s + 1
    out = [(e, pow(a, e, n))]
    for _ in range(s):
        out.append((out[-1][0] * 2, out[-1][1] ** 2 % n))
    return out


def strong_liar(a, n):
    v = [x for _, x in chain(a, n)]
    return v[0] == 1 or n - 1 in v[:-1]


d = Diagram(760, 480)
for y, a, n in [(40, 3, 41), (125, 2, 561)]:
    c = chain(a, n)
    d.text(20, y, f"n = {n}, base {a}", anchor="start", bold=True)
    last = max(i for i, (_, x) in enumerate(c) if x != 1)
    for i, (e, x) in enumerate(c):
        X = 190 + i * 110
        ok = x == n - 1
        fill = "#ffffff" if i != last else PALE["green"] if ok else PALE["red"]
        d.box(X, y - 17, 72, 34, f"{x} = −1" if ok else x, fill=fill, lw=2.5 if i == last else 1.5, size=13)
        d.text(X + 36, y + 30, f"exponent {e}", size=12)
        if i:
            d.line([(X - 38, y), (X - 1, y)], arrow=True)
            d.text(X - 20, y - 10, "sq", size=12)
d.text(630, 34, "prime: 1 is", anchor="start", size=13)
d.text(630, 52, "reached from −1", anchor="start", size=13)
d.text(190, 176, "67 is a square root of 1 other than 1 and −1, so 561 is composite", anchor="start", size=13)

ns = [91, 341, 561, 1105, 1729, 1891]
x0, y0, w, h = 80, 415, 640, 170
f = d.axes(x0, y0, w, h, [], [(v / .8, f"{round(v * 100)}%") for v in (0, .25, .5, .75)],
           ylabel="Share of bases that are liars")
d.line([f(0, .25 / .8), f(1, .25 / .8)], color=GREY, dash="5 4")
for i, n in enumerate(ns):
    F = sum(pow(a, n - 1, n) == 1 for a in range(1, n)) / (n - 1)
    S = sum(strong_liar(a, n) for a in range(1, n)) / (n - 1)
    X = x0 + 22 + i * 104
    for k, (v, col) in enumerate([(F, "ochre"), (S, "blue")]):
        H = v / .8 * h
        d.box(X + 36 * k, y0 - H, 32, H, fill=PALE[col])
        inside = k == 1 and abs(v - .25) < .05
        d.text(X + 36 * k + 16, y0 - H + 12 if inside else y0 - H - 9, f"{100 * v:.0f}", size=12)
    d.text(X + 34, y0 + 16, n, size=13)
    if n in (561, 1105, 1729):
        d.text(X + 34, y0 + 32, "Carmichael", size=12, italic=True)
d.box(200, 456, 14, 14, fill=PALE["ochre"])
d.text(220, 463, "Fermat test (left bars)", anchor="start", size=13)
d.box(420, 456, 14, 14, fill=PALE["blue"])
d.text(440, 463, "Miller-Rabin test (right bars)", anchor="start", size=13)
d.save(__file__)
