"""The call p(a[i]) under call by value, reference, copy-restore and name: the array a and the
private cell x after every step, computed by simulation.
Used by programming-languages/language-concepts/parameter-passing-and-evaluation-strategies."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE


def trace(mode):
    a, i, k = [10, 20], 0, 0
    x = a[k] if mode in ("value", "copy-restore") else None
    states = [(*a, x)]
    i = 1
    states.append((*a, x))
    if x is not None:
        x += 5
    else:
        a[k if mode == "reference" else i] += 5
    states.append((*a, x))
    a[0] *= 2
    states.append((*a, x))
    if mode == "copy-restore":
        a[k] = x
    states.append((*a, x))
    return states


d = Diagram(760, 372)
X0, DX, Y0, DY, W, H = 150, 122, 72, 74, 34, 30
for c, s in enumerate(("call", "i := 1", "x := x + 5", "a[0] := 2 * a[0]", "return")):
    d.text(X0 + c * DX + 51, 22, s, size=13, mono=c not in (0, 4))
modes = ("value", "reference", "copy-restore", "name")
means = ("x is a new cell", "x is the cell a[0]", "new cell, copied back", "x means a[i] now")
for r, (mode, mean) in enumerate(zip(modes, means)):
    y = Y0 + r * DY
    d.text(8, y + 7, "by " + mode, bold=True, anchor="start")
    d.text(8, y + 26, mean, size=12, anchor="start")
    prev = None
    for c, st in enumerate(trace(mode)):
        x = X0 + c * DX
        for j, (name, v) in enumerate(zip(("a[0]", "a[1]", "x"), st)):
            if v is None or (j == 2 and c == 4):
                continue
            px = x + j * W + (6 if j == 2 else 0)
            changed = prev is not None and prev[j] != v
            d.box(px, y, W, H, v, fill=PALE["ochre"] if changed else "#ffffff",
                  lw=2.5 if changed else 1.2, bold=changed, dash="4 3" if j == 2 else None)
            d.text(px + W / 2, y - 10, name, size=12, color=INK if j == 2 else GREY)
        prev = st
d.text(X0, Y0 + 4 * DY - 10, "Thick border and shading: just changed.  Dashed border: the private cell of x, gone after the return.",
       size=12, anchor="start")
d.h = Y0 + 4 * DY + 8
d.save(__file__)
