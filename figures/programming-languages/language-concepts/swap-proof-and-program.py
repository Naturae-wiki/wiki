"""Natural deduction proof that A and B implies B and A beside the program each rule builds.
Used by the page Propositions as types."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(800, 370)
for x0, title, k in ((10, "Proof", 0), (410, "Program", 1)):
    d.text(x0 + 190, 20, title, size=16, bold=True)
    steps = {
        "a1": (95, 60, ("A and B", "p")), "a2": (285, 60, ("A and B", "p")),
        "l": (95, 145, ("B", "snd p")), "r": (285, 145, ("A", "fst p")),
        "pair": (190, 230, ("B and A", "(snd p, fst p)")),
        "lam": (190, 315, ("A and B implies B and A", "λp. (snd p, fst p)")),
    }
    rules = {("a1", "l"): ("take the right part", "snd"), ("a2", "r"): ("take the left part", "fst"),
             ("l", "pair"): ("", ""), ("r", "pair"): ("join both", "make a pair"),
             ("pair", "lam"): ("discharge the assumption", "bind the variable p")}
    for (a, b), names in rules.items():
        (xa, ya, _), (xb, yb, _) = steps[a], steps[b]
        d.line([(x0 + xa, ya + 17), (x0 + xb + (xa - xb) * .25, yb - 17)], arrow=True, color=GREY)
        if names[k]:
            d.text(x0 + (xa + xb) / 2 + (28 if xa != xb else 10), (ya + yb) / 2, names[k], size=13, color=BLUE, anchor="start")
    for key, (x, y, names) in steps.items():
        w = 200 if key == "lam" else 130 if key == "pair" else 90
        d.box(x0 + x - w / 2, y - 17, w, 34, names[k], size=14, mono=bool(k), dash="5 4" if key[0] == "a" else None,
              fill=PALE["green"] if key == "lam" else "#ffffff")
d.text(400, 356, "dashed boxes: the assumption, and the variable that stands for it", size=13, color=GREY)
d.save(__file__)
