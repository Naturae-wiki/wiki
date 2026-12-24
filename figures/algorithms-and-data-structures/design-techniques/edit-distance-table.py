"""Edit distance table for cart and tract with the cells and steps of all optimal alignments (computed).
Used by algorithms-and-data-structures/design-techniques/edit-distance-and-sequence-alignment."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

A, B = "cart", "tract"
D = [[i + j if i * j == 0 else 0 for j in range(len(B) + 1)] for i in range(len(A) + 1)]
for i in range(1, len(A) + 1):
    for j in range(1, len(B) + 1):
        D[i][j] = min(D[i-1][j] + 1, D[i][j-1] + 1, D[i-1][j-1] + (A[i-1] != B[j-1]))

d = Diagram(560, 380)
S, X0, Y0 = 60, 110, 56
C = lambda i, j: (X0 + S * (j + .5), Y0 + S * (i + .5))
seen, steps, todo = {(len(A), len(B))}, [], [(len(A), len(B))]
while todo:
    i, j = todo.pop()
    for a, b, c in ((i-1, j, 1), (i, j-1, 1), (i-1, j-1, int(A[i-1] != B[j-1]) if i and j else 1)):
        if a >= 0 and b >= 0 and D[i][j] == D[a][b] + c:
            steps.append(((a, b), (i, j), c))
            if (a, b) not in seen:
                seen.add((a, b))
                todo.append((a, b))
for j, ch in enumerate(" " + B):
    d.text(C(0, j)[0], 36, ch if j else "empty", size=18 if j else 13, bold=bool(j))
for i, ch in enumerate(" " + A):
    d.text(78, C(i, 0)[1], ch if i else "empty", size=18 if i else 13, bold=bool(i))
    for j in range(len(B) + 1):
        on = (i, j) in seen
        d.box(X0 + S * j, Y0 + S * i, S, S, fill=PALE["ochre"] if on else "#ffffff", stroke=GREY, lw=1)
        d.text(*C(i, j), D[i][j], size=16, bold=on)
for p, q, c in steps:
    (x0, y0), (x1, y1) = C(*p), C(*q)
    t = math.atan2(y1 - y0, x1 - x0)
    a, b = (x0 + 13 * math.cos(t), y0 + 13 * math.sin(t)), (x1 - 13 * math.cos(t), y1 - 13 * math.sin(t))
    col = RED if c else BLUE
    dash = "" if c else ' stroke-dasharray="5 3"'
    d.shapes.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="{col}" stroke-width="2"{dash}/>')
    d._head(*b, t, col)
d.text(X0 + S * 3, 370, "solid arrow: an edit, cost 1; dashed arrow: a match, cost 0", size=13)
d.save(__file__)
