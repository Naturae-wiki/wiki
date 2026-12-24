"""A spin network cut by a surface, and the area eigenvalues of loop quantum gravity.

Areas are in units of 8 pi gamma l_P^2: sums of sqrt(j (j + 1)) over the links that cross the surface.
Used by content/quantum-field-theory/frontiers/loop-quantum-gravity.md.

Run: python figures/quantum-field-theory/frontiers/spin-network-and-area-spectrum.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 300
NODES = {"a": (50, 80), "b": (118, 152), "c": (50, 224), "d": (300, 80), "e": (232, 152), "f": (300, 224)}
# At every node the three spins obey the triangle rule and have an integer sum.
LINKS = [("a", "b", "1/2"), ("b", "c", "1/2"), ("a", "c", "1"), ("d", "e", "1/2"), ("e", "f", "1/2"),
         ("d", "f", "1"), ("a", "d", "1/2"), ("b", "e", "1"), ("c", "f", "1/2")]
CUT_X = 160
A_MAX = 5.0


def sums(limit):
    """Distinct sums of sqrt(j (j + 1)) up to the limit, for any number of links."""
    steps = [sqrt(k * (k + 2)) / 2 for k in range(1, 20)]
    found, front = {0.0}, {0.0}
    while front:
        front = {round(s + t, 6) for s in front for t in steps if s + t <= limit} - found
        found |= front
    return sorted(found - {0.0}), [s for s in steps if s <= limit]


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for p, q, j in LINKS:
    (x1, y1), (x2, y2) = NODES[p], NODES[q]
    out.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{INK}" stroke-width="{3 if j == "1" else 1.6}"/>')
out.append(f'<path d="M{CUT_X} 52V250" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
for x, y in NODES.values():
    out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{BLUE}"/>')
for p, q, j in LINKS:
    t = 0.62 if (p, q) in (("a", "d"), ("b", "e"), ("c", "f")) else 0.5
    x = NODES[p][0] + t * (NODES[q][0] - NODES[p][0])
    y = NODES[p][1] + t * (NODES[q][1] - NODES[p][1])
    out.append(f'<rect x="{x - 14:.1f}" y="{y - 9:.1f}" width="28" height="17" fill="#fff"/>')
    out.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle">{j}</text>')
out.append(f'<text x="{CUT_X}" y="42" text-anchor="middle" fill="{RED}">surface</text>')
out.append('<text x="175" y="275" text-anchor="middle">area = 2 √(1/2·3/2) + √(1·2) = 3.15</text>')

X0, Y0, Y1 = 400, 262, 40


def y(a):
    return Y0 - a / A_MAX * (Y0 - Y1)


many, one = sums(A_MAX)
out.append(f'<path d="M{X0} {Y1 - 6}V{Y0}' + "".join(f"M{X0} {y(k):.1f}h-4" for k in range(6)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="{"".join(f"M{X0 + 20} {y(a):.1f}h85" for a in one)}" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="{"".join(f"M{X0 + 140} {y(a):.1f}h85" for a in many)}" stroke="{RED}"/>')
for k in range(6):
    out.append(f'<text x="{X0 - 8}" y="{y(k) + 4:.1f}" text-anchor="end">{k}</text>')
out.append(f'<text x="{X0 + 62}" y="{Y0 + 20}" text-anchor="middle">one link</text>')
out.append(f'<text x="{X0 + 182}" y="{Y0 + 20}" text-anchor="middle">any number</text>')
out.append(f'<text transform="translate({X0 - 34} {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">area / (8πγ ℓ²)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
