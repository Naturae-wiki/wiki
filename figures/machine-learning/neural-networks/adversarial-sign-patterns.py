"""Score of a four-input linear classifier under all 16 sign perturbations of size eps.
Used by machine-learning/neural-networks/adversarial-examples."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
from itertools import product

w, x = (2, -3, 1, -2), (0.6, 0.3, 0.5, 0.2)
z = sum(a * b for a, b in zip(w, x))
d = Diagram(660, 360)
lo, hi, top = -0.5, 1.3, 0.10
v = lambda s: (s - lo) / (hi - lo)
at = d.axes(70, 300, 420, 250, [(e / top, f"{e:.2f}") for e in (0, 0.02, 0.04, 0.06, 0.08, 0.1)],
            [(v(s), f"{s:g}") for s in (-0.4, 0, 0.4, 0.8, 1.2)], "size ε of the change to every input", "score z")
d.line([at(0, v(0)), at(1, v(0))], color=INK, dash="6 4")
for s in sorted(set(product((1, -1), repeat=4)), key=lambda s: sum(a * b for a, b in zip(s, w)), reverse=True):
    k = sum(a * b for a, b in zip(s, w))
    worst = k == -8
    d.line([at(0, v(z)), at(1, v(z + top * k))], color=RED if worst else GREY, lw=3 if worst else 1)
px, py = at(0.5, v(0))
d.node(px, py, r=5, fill=RED)
d.text(px - 8, py + 20, "ε = 0.05", size=13, color=RED, anchor="end")
ex, ey = at(1, v(z - 0.8))
d.text(ex + 10, ey - 22, "all four signs chosen", size=13, color=RED, anchor="start")
d.text(ex + 10, ey - 6, "against the score", size=13, color=RED, anchor="start")
d.text(ex + 10, at(1, v(0.4))[1], "the other 15 sign", size=13, anchor="start")
d.text(ex + 10, at(1, v(0.4))[1] + 17, "patterns", size=13, anchor="start")
d.text(ex + 10, at(1, v(0))[1]-6, "decision boundary", size=13, anchor="start")
d.save(__file__)
