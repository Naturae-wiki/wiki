"""Total cost of interpreting, compiling at the start, and compiling after 25 calls.
Used by content/programming-languages/compilers/just-in-time-compilation.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

I, C, K = 50, 10, 1000
n0 = K // (I - C)
N, TOP = 100, 5000
d = Diagram(700, 400)
at = d.axes(75, 345, 460, 310, [(n / N, n) for n in range(0, N + 1, 25)],
            [(t / TOP, t) for t in range(0, TOP + 1, 1000)], "number of calls", "")
d.text(20, 14, "total cost in microseconds", size=13, anchor="start")
pt = lambda n, t: at(n / N, t / TOP)
d.line([pt(0, 0), pt(N, N * I)], color=GREY, lw=2, dash="7 4")
d.line([pt(0, K), pt(N, K + N * C)], color=BLUE, lw=2, dash="2 3")
rule = [(0, 0), (n0, n0 * I), (n0, n0 * I + K), (N, n0 * I + K + (N - n0) * C)]
d.line([pt(*p) for p in rule], color=RED, lw=3)
for t, s, c in ((N * I, "interpret only", GREY), (rule[-1][1], "compile after 25", RED), (K + N * C, "compile at start", BLUE)):
    x, y = pt(N, t)
    d.text(x + 10, y, f"{s}: {t}", size=13, anchor="start", color=INK if c == GREY else c)
x, y = pt(n0, n0 * I + K / 2)
d.text(x - 8, pt(n0, n0 * I + 0.8 * K)[1], f"compiling: {K}", size=13, anchor="end", color=RED)
d.save(__file__)
