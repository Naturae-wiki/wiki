"""Natural deduction tree of (p and q) -> r from p -> (q -> r).
Used by discrete-mathematics/logic-and-proof/natural-deduction."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(700, 350)


def leaf(x, y, s, w, **k):
    d.box(x - w / 2, y - 15, w, 30, s, size=15, **k)


def rule(x0, x1, y, name):
    d.line([(x0, y), (x1, y)])
    d.text(x1 + 8, y, name, size=13, anchor="start", color=BLUE)


leaf(290, 40, "p and q", 90, dash="5 3")
rule(240, 340, 68, "and-elimination")
leaf(110, 96, "p → (q → r)", 120, lw=2.6)
d.text(290, 96, "p", size=15)
rule(45, 340, 124, "→ elimination")
d.text(192, 152, "q → r", size=15)
leaf(520, 96, "p and q", 90, dash="5 3")
rule(470, 570, 124, "and-elimination")
d.text(520, 152, "q", size=15)
rule(150, 570, 182, "→ elimination")
d.text(360, 210, "r", size=15)
rule(280, 440, 240, "→ introduction (discharges both)")
d.text(360, 268, "(p and q) → r", size=15, bold=True)
d.box(60, 312, 30, 20, dash="5 3")
d.text(98, 322, "discharged supposition", size=13, anchor="start")
d.box(330, 312, 30, 20, lw=2.6)
d.text(368, 322, "open premise", size=13, anchor="start")
d.save(__file__)
