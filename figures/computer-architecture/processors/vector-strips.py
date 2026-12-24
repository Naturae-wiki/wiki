"""Strip mining of ten elements with four lanes, against ten scalar steps.
Used by computer-architecture/processors/vector-instructions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

N, LANES, W = 10, 4, 46
strips, i = [], 0
while i < N:
    vl = min(LANES, N - i)
    strips.append((i, vl))
    i += vl
d = Diagram(700, 270)
X = 150
d.text(X - 14, 46, "scalar loop", anchor="end", bold=True)
d.cells(X, 30, [f"x{i}" for i in range(N)], w=W, fills={i: PALE["grey"] for i in range(N)})
d.text(X + N * W + 12, 46, f"{N} steps", anchor="start")
d.text(X - 14, 118, "vector loop", anchor="end", bold=True)
for k, (s, vl) in enumerate(strips):
    y = 102 + k * 46
    x = X + k * LANES * W * 0.5
    d.text(x - 10 if k else X - 14, y + (16 if k else 0) + (0 if k else 34), f"strip {k + 1}", anchor="end", size=13)
    for j in range(LANES):
        on = j < vl
        d.box(x + j * W, y, W, 32, f"x{s + j}" if on else "off", fill=PALE["blue"] if on else "#ffffff",
              stroke=BLUE if on else GREY, dash=None if on else "4 3", color=INK if on else GREY)
    d.text(x + LANES * W + 12, y + 16, f"vl = {vl}", anchor="start")
d.text(X + 200, 252, f"{len(strips)} strips; the lanes marked off do no work in the last one", size=13)
d.save(__file__)
