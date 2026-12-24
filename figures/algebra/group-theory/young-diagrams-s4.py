"""Young diagrams of the five irreducible representations of S4, with hook lengths.

Each box shows its hook length h (1 + boxes to its right + boxes below it). The hook length
formula d = n! / (product of hooks) gives the dimension of each irrep, printed under the
diagram; the squares of the dimensions add up to 4! = 24.
Used by content/algebra/group-theory/permutation-group-and-young-tableaux.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/group-theory/young-diagrams-s4.py
"""
from math import factorial, prod
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 268
BOX = 30
PARTITIONS = [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
NAMES = ["trivial", "standard", "", "standard ⊗ sign", "sign"]
X_LEFT = [20, 175, 300, 405, 520]   # left edge of each diagram
Y_TOP = 40


def hooks(lam):
    """Hook length of every box, row by row."""
    cols = [sum(1 for r in lam if r > j) for j in range(lam[0])]
    return [[(lam[i] - j - 1) + (cols[j] - i - 1) + 1 for j in range(lam[i])]
            for i in range(len(lam))]


def dim(lam):
    return factorial(sum(lam)) // prod(h for row in hooks(lam) for h in row)


dims = [dim(lam) for lam in PARTITIONS]
assert sum(d * d for d in dims) == factorial(4)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for lam, x0, name, d in zip(PARTITIONS, X_LEFT, NAMES, dims):
    hk = hooks(lam)
    for i, row in enumerate(hk):
        for j, h in enumerate(row):
            x, y = x0 + j * BOX, Y_TOP + i * BOX
            out.append(f'<rect x="{x}" y="{y}" width="{BOX}" height="{BOX}" fill="white" '
                       f'stroke="{INK}" stroke-width="1.5"/>')
            out.append(f'<text x="{x + BOX // 2}" y="{y + BOX // 2 + 5}" text-anchor="middle" '
                       f'fill="{BLUE}" font-size="14">{h}</text>')
    cx = x0 + lam[0] * BOX // 2
    label = "(" + ",".join(map(str, lam)) + ")" if lam != (1, 1, 1, 1) else "(1⁴)"
    out.append(f'<text x="{cx}" y="{Y_TOP - 12}" text-anchor="middle">{label}</text>')
    hp = "·".join(str(h) for row in hk for h in row)
    yb = Y_TOP + 4 * BOX + 28
    out.append(f'<text x="{cx}" y="{yb}" text-anchor="middle" font-size="11">24/({hp})</text>')
    out.append(f'<text x="{cx}" y="{yb + 20}" text-anchor="middle" fill="{RED}" '
               f'font-weight="bold">d = {d}</text>')
    if name:
        out.append(f'<text x="{cx}" y="{yb + 38}" text-anchor="middle" font-size="10">{name}</text>')
total = " + ".join(f"{d}²" for d in dims)
out.append(f'<text x="{W // 2}" y="{H - 6}" text-anchor="middle">'
           f'{total} = {sum(d * d for d in dims)} = 4!</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
