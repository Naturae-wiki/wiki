"""Rate-distortion function 1 - H(D) of fair bits, with schemes that drop bits or send majority votes of n bits.
Used by information-theory/source-coding/lossy-compression."""
import sys
from math import comb, log2
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

R = lambda D: 1 + D * log2(D) + (1 - D) * log2(1 - D) if 0 < D < 1 else 1
d = Diagram(660, 400)
at = d.axes(70, 340, 540, 290, [(k / 5, f"{k / 10:.1f}") for k in range(6)], [(k / 4, f"{k / 4:g}") for k in range(5)],
            "distortion D (fraction of wrong bits)", "rate (bits sent per source bit)")
px = lambda D, r: at(2 * D, r)
curve = [(k / 1000, R(k / 1000)) for k in list(range(0, 20, 2)) + list(range(20, 501, 8))]
d.shapes.append('<path d="M' + " L".join("%.1f %.1f" % px(*p) for p in curve + [(.5, 0), (0, 0)])
                + f' Z" fill="{PALE["grey"]}" stroke="none"/>')
d.shapes.append('<path d="M' + " L".join("%.1f %.1f" % px(*p) for p in curve) + f'" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
a, b = px(0, 1), px(.5, 0)
d.shapes.append(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 4"/>')
d.text(*px(.32, .42), "drop bits and guess", color=RED, anchor="start")
for n in (3, 5, 7):
    D = sum(comb(n, k) * min(k, n - k) for k in range(n + 1)) / 2**n / n
    x, y = px(D, 1 / n)
    d.node(x, y, r=5, fill=OCHRE)
    d.text(x + 11, y, f"n = {n}", anchor="start", size=13)
d.node(*px(.29, .8), r=5, fill=OCHRE)
d.text(*px(.303, .8), "majority vote of n bits", anchor="start")
d.text(*px(.095, .16), "impossible", size=15, italic=True)
d.text(*px(.075, .66), "R(D)", color=BLUE, anchor="start", bold=True)
d.save(__file__)
