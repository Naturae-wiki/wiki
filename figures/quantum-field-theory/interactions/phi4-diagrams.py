"""The first Feynman diagrams of phi^4 theory with their symmetry factors.

Top: the connected two-point diagrams of order lambda and lambda^2. Bottom: the four-point vertex,
one of the three one-loop four-point diagrams, and the vacuum bubble of order lambda. The number of
Wick pairings behind each diagram is counted by enumeration, and S = n! (4!)^n / pairings
(for a fixed labelling of the external points) is written under each drawing.
Used by content/quantum-field-theory/interactions/feynman-diagrams.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/interactions/phi4-diagrams.py
"""
from collections import Counter
from math import factorial
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330


def pairings(items):
    """Every way to split a list of even length into unordered pairs."""
    if not items:
        yield []
        return
    for i in range(1, len(items)):
        for rest in pairings(items[1:i] + items[i + 1:]):
            yield [(items[0], items[i])] + rest


def count(ext, n, lines):
    """Pairings giving the lines (a multiset of vertex pairs), up to relabelling of the vertices."""
    ends = list(ext) + [v for v in "zw"[:n] for _ in range(4)]

    def key(pairs, swap=False):
        m = {"z": "w", "w": "z"} if swap and n == 2 else {}
        return tuple(sorted("".join(sorted(m.get(c, c) for c in p)) for p in pairs))
    wanted = {key(lines), key(lines, True)}
    c = Counter(key((ends[a], ends[b]) for a, b in p) for p in pairings(list(range(len(ends)))))
    return sum(c[k] for k in wanted)


lines, dots, text = [], [], []


def ext(d):
    lines.append(f'<path d="{d}" stroke="{BLUE}"/>')


def loop(d):
    lines.append(f'<path d="{d}" stroke="{RED}" stroke-dasharray="6 3"/>')


def vertex(x, y):
    dots.append(f'<circle cx="{x}" cy="{y}" r="4.5"/>')


def label(x, y, name, order, pairs, n):
    s = factorial(n) * 24**n // pairs
    text.append(f'<text x="{x}" y="{y}">{name}</text>')
    text.append(f'<text x="{x}" y="{y + 17}">order λ{"²" if n == 2 else ""}, '
                f'S = {s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'text-anchor="middle">']
# --- Two-point diagrams ---
y, ly = 92, 124
x = 88
ext(f"M{x - 58} {y}H{x + 58}")
loop(f"M{x} {y}c-50 -60 50 -60 0 0")
vertex(x, y)
label(x, ly, "(a) tadpole", 1, count("xy", 1, ["xz", "yz", "zz"]), 1)
x = 256
ext(f"M{x - 66} {y}H{x + 66}")
loop(f"M{x - 26} {y}c-46 -56 46 -56 0 0M{x + 26} {y}c-46 -56 46 -56 0 0")
vertex(x - 26, y)
vertex(x + 26, y)
label(x, ly, "(b) chain", 2, count("xy", 2, ["xz", "zz", "zw", "ww", "yw"]), 2)
x = 424
ext(f"M{x - 58} {y}H{x + 58}")
loop(f"M{x} {y}C{x - 26} {y - 12} {x - 26} {y - 32} {x} {y - 40}"
     f"C{x + 26} {y - 32} {x + 26} {y - 12} {x} {y}M{x} {y - 40}c-40 -46 40 -46 0 0")
vertex(x, y)
vertex(x, y - 40)
label(x, ly, "(c) double loop", 2, count("xy", 2, ["xz", "yz", "zw", "zw", "ww"]), 2)
x = 592
ext(f"M{x - 66} {y}H{x - 34}M{x + 34} {y}H{x + 66}")
loop(f"M{x - 34} {y}H{x + 34}M{x - 34} {y}A34 30 0 0 1 {x + 34} {y}M{x - 34} {y}A34 30 0 0 0 {x + 34} {y}")
vertex(x - 34, y)
vertex(x + 34, y)
label(x, ly + 14, "(d) sunset", 2, count("xy", 2, ["xz", "zw", "zw", "zw", "yw"]), 2)
out.append(f'<path d="M30 166H{W - 30}" stroke="{INK}" stroke-width="0.6"/>')
# --- Four-point diagrams and vacuum bubble ---
y, ly = 230, 290
x = 120
ext(f"M{x - 38} {y - 32}L{x + 38} {y + 32}M{x - 38} {y + 32}L{x + 38} {y - 32}")
vertex(x, y)
label(x, ly, "(e) four-point vertex", 1, count("abcd", 1, ["az", "bz", "cz", "dz"]), 1)
x = 340
ext(f"M{x - 68} {y - 32}L{x - 34} {y}L{x - 68} {y + 32}M{x + 68} {y - 32}L{x + 34} {y}L{x + 68} {y + 32}")
loop(f"M{x - 34} {y}A34 24 0 0 1 {x + 34} {y}M{x - 34} {y}A34 24 0 0 0 {x + 34} {y}")
vertex(x - 34, y)
vertex(x + 34, y)
label(x, ly, "(f) one-loop four-point", 2, count("abcd", 2, ["az", "bz", "zw", "zw", "cw", "dw"]), 2)
x = 560
loop(f"M{x} {y}c-60 -46 -60 46 0 0c60 -46 60 46 0 0")
vertex(x, y)
label(x, ly, "(g) vacuum bubble", 1, count("", 1, ["zz", "zz"]), 1)

out += ['<g fill="none" stroke-width="2.2">', *lines, "</g>", *dots, *text, "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
