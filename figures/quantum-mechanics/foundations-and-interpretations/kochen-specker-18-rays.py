"""The 18 rays in 9 orthogonal bases of a four-dimensional space, with a best failed attempt.

Each column is an orthogonal basis; each ray appears in exactly two columns and carries the same
letter in both. The script checks this, then finds by exhaustive search a largest set of rays
that can be given the value 1 with at most one in each column: four rays, covering eight columns.
Used by content/quantum-mechanics/foundations-and-interpretations/kochen-specker-theorem.md.
Run: python figures/quantum-mechanics/foundations-and-interpretations/kochen-specker-18-rays.py
"""
from collections import Counter
from itertools import combinations
from pathlib import Path

INK, RED, GREEN = "#2b2724", "#8C3B2E", "#5B7F3A"
BASES = [
    [(0, 0, 0, 1), (0, 0, 1, 0), (1, 1, 0, 0), (1, -1, 0, 0)],
    [(0, 0, 0, 1), (0, 1, 0, 0), (1, 0, 1, 0), (1, 0, -1, 0)],
    [(0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 1), (1, 0, 0, -1)],
    [(1, -1, 1, -1), (1, -1, -1, 1), (1, 1, 0, 0), (0, 0, 1, 1)],
    [(1, -1, 1, -1), (1, 1, 1, 1), (1, 0, -1, 0), (0, 1, 0, -1)],
    [(1, -1, -1, 1), (1, 1, 1, 1), (1, 0, 0, -1), (0, 1, -1, 0)],
    [(1, 1, -1, 1), (1, 1, 1, -1), (1, -1, 0, 0), (0, 0, 1, 1)],
    [(1, 1, -1, 1), (-1, 1, 1, 1), (1, 0, 1, 0), (0, 1, 0, -1)],
    [(1, 1, 1, -1), (-1, 1, 1, 1), (1, 0, 0, 1), (0, 1, -1, 0)],
]
count = Counter(v for b in BASES for v in b)
assert len(count) == 18 and set(count.values()) == {2}
assert all(sum(p * q for p, q in zip(u, v)) == 0 for b in BASES for u, v in combinations(b, 2))
rays = list(count)


def allowed(chosen):
    return all(sum(v in chosen for v in b) <= 1 for b in BASES)


assert not any(allowed(set(c)) for c in combinations(rays, 5))
# Among the largest allowed sets, take one that leaves the last column without a 1.
ones = next(set(c) for c in combinations(rays, 4)
            if allowed(set(c)) and not any(v in c for v in BASES[-1]))

W, CW, CH, X0, Y0 = 660, 70, 44, 15, 40
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 270" width="{W}" height="270" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
for j, basis in enumerate(BASES):
    x = X0 + j * CW
    out.append(f'<text x="{x + CW / 2}" y="28" font-weight="bold">basis {j + 1}</text>')
    for i, v in enumerate(basis):
        y, on = Y0 + i * CH, v in ones
        style = f'fill="{GREEN}" fill-opacity="0.25"' if on else 'fill="none"'
        out.append(f'<rect x="{x + 2}" y="{y + 2}" width="{CW - 4}" height="{CH - 4}" {style} stroke="{INK}" '
                   f'stroke-width="{2 if on else 0.7}"/>')
        letter = chr(65 + rays.index(v))
        out.append(f'<text x="{x + CW / 2}" y="{y + 18}" font-weight="bold">{letter}{" = 1" if on else ""}</text>')
        vec = " ".join(str(n).replace("-", "−") for n in v)
        out.append(f'<text x="{x + CW / 2}" y="{y + 34}" font-size="11">{vec}</text>')
    total = sum(v in ones for v in basis)
    color = f' fill="{RED}" font-weight="bold"' if total == 0 else ""
    out.append(f'<text x="{x + CW / 2}" y="{Y0 + 4 * CH + 18}"{color}>{"sum 1" if total else "sum 0 !"}</text>')
out.append(f'<text x="{W / 2}" y="258" font-size="11.5">Same letter = same ray. Every ray sits in two columns, so the nine sums '
           'always add up to an even number.</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
