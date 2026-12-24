"""Depth buffer on one scanline: surfaces A and B, buffer after each. Used by hidden-surface-removal."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

A = {x: 0.20 + 0.10 * x for x in range(8)}
B = {x: 0.45 for x in range(2, 8)}
d = Diagram(640, 350)
X, W = 190, 52
depth, image = [1.0] * 8, [""] * 8
for x in range(8):
    d.text(X + W * x + W / 2, 22, x, size=13)
d.text(X - 14, 22, "pixel", size=13, anchor="end")


def row(y, name, values, owners):
    d.text(X - 14, y + 17, name, size=13, anchor="end")
    fills = {i: PALE["blue"] if o == "A" else PALE["ochre"] for i, o in enumerate(owners) if o}
    d.cells(X, y, values, w=W, h=34, fills=fills, size=13)


y = 40
for name, s in (("A", A), ("B", B)):
    row(y, f"depth of {name}", [f"{s[x]:.2f}" if x in s else "" for x in range(8)], [name if x in s else "" for x in range(8)])
    for x, z in s.items():
        if z < depth[x]:
            depth[x], image[x] = z, name
    row(y + 46, f"buffer after {name}", [f"{v:.2f}" for v in depth], image)
    y += 112
row(y + 8, "surface shown", image, image)
d.text(X + 4 * W, y + 66, "B replaces A only where the depth of B is smaller", size=13)
d.save(__file__)
