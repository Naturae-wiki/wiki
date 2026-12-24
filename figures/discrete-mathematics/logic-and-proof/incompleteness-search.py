"""Left: the machine D that searches for a proof of the sentence G = "D does not halt on its own
description". Right: true, false, provable and refutable sentences of a sound theory T.
Used by discrete-mathematics/logic-and-proof/godel-incompleteness-theorems."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

d = Diagram(800, 370)
d.text(20, 20, "(a) The machine D, run on its own description", anchor="start", bold=True)
d.box(80, 50, 210, 44, "take the next text", r=8, fill=PALE["grey"])
d.box(80, 134, 210, 58, "is it a proof in T of\nG = “D does not halt”?", r=8, fill=PALE["blue"])
d.box(80, 242, 210, 44, "halt", r=8, fill=PALE["red"])
d.line([(185, 94), (185, 133)], arrow=True)
d.line([(185, 192), (185, 241)], arrow=True)
d.text(196, 216, "yes", anchor="start")
d.line([(80, 163), (40, 163), (40, 72), (79, 72)], arrow=True)
d.text(34, 118, "no", anchor="end")
d.text(185, 310, "Then G would be false and T would")
d.text(185, 330, "prove G and not G. If T is consistent,")
d.text(185, 350, "this box is never reached.")

x, y, w, h = 410, 72, 185, 270
d.text(400, 20, "(b) Sentences of arithmetic, for a T that", anchor="start", bold=True)
d.text(400, 38, "proves only true sentences", anchor="start", bold=True)
for k, (name, inner, col, ins, out) in enumerate([
        ("true", "proved by T", "blue", ["0 = 0", "S0 + S0 = SS0", "not (S0 = 0)"], ["G", "Con(T)"]),
        ("false", "refuted by T", "red", ["not (0 = 0)", "not (S0 + S0 = SS0)", "S0 = 0"], ["not G", "not Con(T)"])]):
    X = x + k * w
    d.box(X, y, w, h)
    d.text(X + w / 2, y - 12, name, italic=True)
    d.box(X + 12, y + 12, w - 24, 140, fill=PALE[col], r=12)
    d.text(X + w / 2, y + 30, inner, bold=True)
    for i, s in enumerate(ins):
        d.text(X + w / 2, y + 62 + 28 * i, s)
    d.text(X + w / 2, y + 176, "not " + inner.split()[0], bold=True)
    for i, s in enumerate(out):
        d.text(X + w / 2, y + 206 + 28 * i, s)
d.save(__file__)
