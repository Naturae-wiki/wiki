"""Box, Gaussian and median 3x3 filters on a 5x5 image with an edge and a spike.
Used by content/computer-graphics/images/image-filtering.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE


img = [[10, 10, 10, 50, 50] for _ in range(5)]
img[2][1] = 100


def windows(f):
    return [[f([img[y + j][x + i] for j in (-1, 0, 1) for i in (-1, 0, 1)]) for x in (1, 2, 3)] for y in (1, 2, 3)]


def weighted(k):
    return lambda v: sum(a * b for a, b in zip(k, v)) / sum(k)


d = Diagram(740, 270)


def grid(x0, y0, vals, title, w=42):
    d.text(x0 + w * len(vals[0]) / 2, 30, title, bold=True)
    for r, row in enumerate(vals):
        for c, v in enumerate(row):
            g = round(255 - 1.15 * v)
            d.box(x0 + c * w, y0 + r * w, w, w, f"{v:.1f}".rstrip("0").rstrip(".") if v % 1 else str(int(v)),
                  fill=f"#{g:02x}{g:02x}{g:02x}", lw=1, size=13)


grid(20, 50, img, "image")
d.box(20 + 42, 50 + 42, 126, 126, stroke=RED, lw=3)
grid(268, 92, windows(weighted([1] * 9)), "box")
grid(428, 92, windows(weighted([1, 2, 1, 2, 4, 2, 1, 2, 1])), "Gaussian")
grid(588, 92, windows(lambda v: sorted(v)[4]), "median")
d.text(490, 243, "results for the nine pixels inside the thick frame (darker = larger)", size=13)
d.save(__file__)
