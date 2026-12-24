"""Majority of three bits as AND-OR and as NAND-NAND, with the computed value on every wire.
Used by boolean-algebra-and-logic-gates."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE

A = {"a": 1, "b": 0, "c": 1}
TERMS = [("a", "b"), ("a", "c"), ("b", "c")]
d = Diagram(760, 330)


def gate(x, y, kind, w=54, h=44):
    """Gate with left edge x, centred on y; returns the x of its output."""
    t, b = y - h / 2, y + h / 2
    if kind in ("AND", "NAND"):
        p = f"M{x} {t} H{x + w - h / 2} A{h / 2} {h / 2} 0 0 1 {x + w - h / 2} {b} H{x} Z"
    else:
        p = (f"M{x} {t} H{x + w * .35} Q{x + w * .8} {t} {x + w} {y} Q{x + w * .8} {b} {x + w * .35} {b} "
             f"H{x} Q{x + w * .3} {y} {x} {t} Z")
    d.shapes.append(f'<path d="{p}" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    if kind == "NAND":
        d.node(x + w + 5, y, r=5)
        return x + w + 10
    return x + w


def value(x, y, v):
    d.text(x, y, v, bold=True, color=RED if v else BLUE)


for X, inner, outer in ((0, "AND", "OR"), (380, "NAND", "NAND")):
    d.text(X + 190, 18, "AND and OR gates" if inner == "AND" else "NAND gates only", bold=True)
    outs = []
    for i, (p, q) in enumerate(TERMS):
        y = 80 + i * 95
        for k, name in enumerate((p, q)):
            yy = y - 11 + 22 * k
            d.line([(X + 62, yy), (X + 115, yy)])
            d.text(X + 38, yy, f"{name} = {A[name]}")
        v = A[p] & A[q]
        v = v if inner == "AND" else 1 - v
        x1 = gate(X + 115, y, inner)
        d.text(X + 138, y, inner, size=12)
        outs.append(v)
        yy = 175 + (i - 1) * 14
        xm = X + 225
        d.line([(x1, y), (xm, y), (xm, yy), (X + 280, yy)] if i != 1 else [(x1, y), (X + 280, y)])
        value(X + 205, y - 14, v)
    m = max(outs) if outer == "OR" else 1 - min(outs)
    assert m == (sum(A.values()) >= 2)
    x1 = gate(X + 268, 175, outer, w=62, h=56)
    d.text(X + 300, 175, outer, size=12)
    d.line([(x1, 175), (X + 358, 175)])
    value(X + 349, 160, m)
    d.text(X + 349, 192, "m")
d.line([(380, 40), (380, 310)], color="#8a837c", lw=.8, dash="4 4")
d.save(__file__)
