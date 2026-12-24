"""Two coin tosses against two Hadamard gates: every step's weight and the sums over histories, computed.
Used by theory-of-computation/computational-complexity/randomised-and-quantum-complexity-classes."""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREY, INK, PALE, RED

d = Diagram(760, 330)


def panel(x0, title, step, square, unit):
    d.text(x0 + 150, 18, title, size=15, bold=True)
    col = [x0 + 20, x0 + 135, x0 + 250]
    row = [105, 215]
    mid = [step(0, m) for m in (0, 1)]
    for m in (0, 1):
        w = mid[m]
        d.edge((col[0], 160), (col[1], row[m]), f"{w:.2f}" if m == 0 else "", arrow=True, color=BLUE)
        if m:
            d.text((col[0] + col[1]) / 2 - 8, 204, f"{w:.2f}", size=13, color=BLUE)
        d.node(col[1], row[m], m)
        for e in (0, 1):
            w = step(m, e)
            neg = w < 0
            d.edge((col[1], row[m]), (col[2], row[e]), arrow=True, color=RED if neg else BLUE, dash="6 4" if neg else None)
            if m == e:
                d.text(x0 + 186, row[m] + (-13 if m == 0 else 16), f"{w:.2f}".replace("-", "−"), size=13, color=RED if neg else BLUE)
            else:
                t = .27
                d.text(col[1] + t * 115 + 17, row[m] + t * (row[e] - row[m]) - 5 if m == 0 else row[m] + t * (row[e] - row[m]) + 6,
                       f"{w:.2f}", size=13, color=BLUE)
    d.node(col[0], 160, 0, fill=PALE["grey"])
    for e in (0, 1):
        terms = [mid[m] * step(m, e) for m in (0, 1)]
        tot = sum(terms)
        p = tot ** 2 if square else tot
        d.node(col[2], row[e], e, fill=PALE["green"] if p > .01 else "#ffffff")
        s = f"{terms[0]:.2f} {'−' if terms[1] < 0 else '+'} {abs(terms[1]):.2f} = {abs(tot):.2f}"
        y = 48 if e == 0 else 262
        d.text(col[2], y, s, size=13)
        d.text(col[2], y + 18, f"probability {p:.2f}", size=13, bold=True)
    d.text(x0 + 150, 312, unit, size=13, color=GREY)


panel(20, "two coin tosses", lambda a, b: .5, False, "numbers on arrows: probabilities")
panel(410, "two Hadamard gates", lambda a, b: (-1) ** (a * b) / sqrt(2), True, "numbers on arrows: amplitudes")
d.line([(376, 40), (376, 300)], color=GREY, dash="3 5")
d.save(__file__)
