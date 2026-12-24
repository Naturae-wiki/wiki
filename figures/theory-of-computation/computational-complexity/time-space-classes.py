"""Left: steps of a one-tape and a two-tape machine for 0^n 1^n, counted by running both.
Right: the nested classes L, P, PSPACE, EXP and the two separations that are proved.
Used by theory-of-computation/computational-complexity/time-and-space-complexity."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

delta = {("a", "0"): ("b", "_", 1), ("a", "_"): ("accept", "_", 1),
         ("b", "0"): ("b", "0", 1), ("b", "1"): ("b", "1", 1), ("b", "_"): ("c", "_", -1),
         ("c", "1"): ("d", "_", -1),
         ("d", "0"): ("d", "0", -1), ("d", "1"): ("d", "1", -1), ("d", "_"): ("a", "_", 1)}


def one_tape(word):
    tape, pos, state, steps = dict(enumerate(word)), 0, "a", 0
    while state != "accept":
        state, tape[pos], move = delta[state, tape.get(pos, "_")]
        pos, steps = pos + move, steps + 1
    return steps


def two_tapes(word):
    """copy the zeros to tape 2, then match each 1 against one of them"""
    second, i, j, state, steps = {}, 0, 0, "copy", 0
    while state != "accept":
        s, t = (word[i] if i < len(word) else "_"), second.get(j, "_")
        steps += 1
        if state == "copy" and s == "0":
            second[j] = "0"; i += 1; j += 1
        elif state == "copy" and s == "1":
            j -= 1; state = "match"
        elif state == "match" and s == "1" and t == "0":
            i += 1; j -= 1
        elif s == "_" and t == "_":
            state = "accept"
        else:
            raise ValueError("rejected")
    return steps


sizes = [4, 8, 16, 32, 64, 128, 256, 512, 1024]
curves = [[f("0" * (n // 2) + "1" * (n // 2)) for n in sizes] for f in (one_tape, two_tapes)]
for n, a, b in zip(sizes, *curves):
    assert a == n * n // 2 + 3 * n // 2 + 1 and b == n + 2
    print(n, a, b, (n // 2).bit_length())
d = Diagram(780, 380)
w, h = 290, 280
at = d.axes(70, 325, w, h, [((math.log2(n) - 2) / 8, n) for n in sizes[::2]],
            [(k / 20, f"{2 ** k:,}") for k in range(0, 21, 5)], "input length n")
d.text(70, 22, "steps (both scales logarithmic)", size=13, anchor="start")
for c, col, dash in zip(curves, (RED, BLUE), (None, "6 4")):
    pts = [at((math.log2(n) - 2) / 8, math.log2(v) / 20) for n, v in zip(sizes, c)]
    d.line(pts, color=col, lw=2.5, dash=dash)
    for p in pts:
        d.node(*p, r=3.5, fill=col, stroke=col)
d.text(205, 118, "one tape", size=14, color=RED)
d.text(300, 252, "two tapes", size=14, color=BLUE)
cx, base = 580, 345
for name, ww, hh, fill in [("EXP", 370, 300, PALE["grey"]), ("PSPACE", 300, 230, PALE["red"]),
                           ("P", 220, 155, PALE["blue"]), ("L", 120, 75, PALE["ochre"])]:
    d.box(cx - ww / 2, base - hh, ww, hh, fill=fill, r=16)
    d.text(cx, base - hh + 20, name, size=15, bold=True)
    base -= 12
d.text(cx, 22, "proved: L ≠ PSPACE and P ≠ EXP", size=14)
d.save(__file__)
