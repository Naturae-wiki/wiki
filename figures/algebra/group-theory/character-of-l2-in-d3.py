"""Character of the angular-momentum l = 2 representation and its splitting in a D3 environment.

Left: the character of a rotation by an angle theta in the l = 2 representation of the rotation
group, chi(theta) = sin(5 theta / 2) / sin(theta / 2), with its values at the three classes of
D3 marked: the identity (5), the rotations by 120 degrees (-1) and the half-turns (1).
Right: decomposing (5, -1, 1) with the orthogonality relations gives A1 + 2E, so a five-fold
level splits into one non-degenerate and two doubly degenerate levels (spacings schematic).
Used by content/algebra/group-theory/character-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/group-theory/character-of-l2-in-d3.py
"""
from math import pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
L = 2
X0, X1 = 60, 340            # left plot: pixel columns of theta = 0 and theta = 2 pi
Y_TOP, Y_BOT = 30, 250      # chi from 5 (top) to -2 (bottom)
CHI_MAX, CHI_MIN = 5.5, -2.0
CLASSES = [("E", 0.0, RED, "circle"), ("2C₃", 2 * pi / 3, BLUE, "square"),
           ("3C₂", pi, GREEN, "triangle")]
SIZES = [1, 2, 3]
TABLE = {"A₁": [1, 1, 1], "A₂": [1, 1, -1], "E": [2, -1, 0]}


def chi(theta, l=L):
    """Character of a rotation by theta in the spin-l representation."""
    if abs(sin(theta / 2)) < 1e-12:
        return 2 * l + 1
    return sin((l + 0.5) * theta) / sin(theta / 2)


def px(t):
    return round(X0 + t / (2 * pi) * (X1 - X0))


def py(c):
    return round(Y_BOT - (c - CHI_MIN) / (CHI_MAX - CHI_MIN) * (Y_BOT - Y_TOP))


def it(s):
    """Symbols stay upright: cairosvg misplaces italic tspans inside centred text."""
    return s


def marker(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{color}"/>'
    return f'<polygon points="{x},{y - 6} {x - 6},{y + 4} {x + 6},{y + 4}" fill="{color}"/>'


values = [chi(t) for _, t, _, _ in CLASSES]
mult = {k: round(sum(s * a * b for s, a, b in zip(SIZES, v, values)) / 6) for k, v in TABLE.items()}

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{X0} {Y_TOP}V{Y_BOT}M{X0} {py(0)}H{X1}"/>']
ticks = "".join(f"M{X0} {py(c)}h-4" for c in range(-2, 6))
ticks += "".join(f"M{px(k * pi / 3)} {py(0)}v4" for k in range(7))
out.append(f'<path d="{ticks}"/>')
pts = " ".join(f"{px(t)},{py(chi(t))}" for t in (2 * pi * i / 240 for i in range(241)))
out.append(f'<polyline points="{pts}" stroke-width="2"/>')
for _, t, color, _ in CLASSES:
    out.append(f'<path d="M{px(t)} {py(0)}V{py(chi(t))}" stroke="{color}" stroke-dasharray="4 3"/>')
out.append("</g>")
for name, t, color, kind in CLASSES:
    out.append(marker(kind, px(t), py(chi(t)), color))
out.append('<g text-anchor="end">')
for c in range(-2, 6):
    out.append(f'<text x="{X0 - 7}" y="{py(c) + 4}">{str(c).replace("-", "−")}</text>')
out.append("</g>")
out.append('<g text-anchor="middle">')
for k, lab in enumerate(["0", "π/3", "2π/3", "π", "4π/3", "5π/3", "2π"]):
    if k:
        out.append(f'<text x="{px(k * pi / 3)}" y="{py(0) + 17}">{lab}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y_BOT + 36}">rotation angle {it("θ")}</text>')
out.append(f'<text transform="translate(18 {(Y_TOP + Y_BOT) // 2}) rotate(-90)">'
           f'character {it("χ")}({it("θ")}) for {it("l")} = 2</text>')
out.append("</g>")
labels = [(px(0) + 12, py(values[0]) + 4, f"E: {values[0]:.0f}", RED),
          (px(2 * pi / 3) + 10, py(values[1]) + 18, f"2C₃: {values[1]:.0f}".replace("-", "−"), BLUE),
          (px(pi) + 10, py(values[2]) - 8, f"3C₂: {values[2]:.0f}", GREEN)]
for x, y, s, c in labels:
    out.append(f'<text x="{x}" y="{y}" fill="{c}">{s}</text>')

# Right: level splitting (schematic spacings)
XL, XR = 420, 600
y5 = 140
levels = [("A₁", 1, 90, OCHRE, ""), ("E", 2, 150, BLUE, "6 3"), ("E", 2, 195, BLUE, "6 3")]
assert sum(d for _, d, *_ in levels) == 2 * L + 1 and mult == {"A₁": 1, "A₂": 0, "E": 2}
out.append(f'<g fill="none" stroke="{INK}" stroke-width="2">')
out.append(f'<path d="M{XL - 20} {y5}h60"/>')
for _, d, y, c, dash in levels:
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{XR - 60} {y}h60" stroke="{c}"{st}/>')
out.append("</g>")
out.append(f'<g fill="none" stroke="{INK}" stroke-dasharray="2 3">')
for _, d, y, c, _ in levels:
    out.append(f'<path d="M{XL + 42} {y5}L{XR - 62} {y}"/>')
out.append("</g>")
out.append(f'<text x="{XL + 10}" y="{y5 - 10}" text-anchor="middle">5 states</text>')
out.append(f'<text x="{XL + 10}" y="{y5 + 22}" text-anchor="middle">{it("l")} = 2</text>')
for name, d, y, c, _ in levels:
    out.append(f'<text x="{XR + 8}" y="{y + 4}" fill="{c}">{name} ({d})</text>')
out.append(f'<text x="{(XL + XR) // 2}" y="40" text-anchor="middle">full rotation group → {it("D")}₃</text>')
out.append(f'<text x="{(XL + XR) // 2}" y="262" text-anchor="middle">5 = 1 + 2 + 2</text>')
out.append(f'<text x="{(XL + XR) // 2}" y="280" text-anchor="middle" font-size="10">'
           f'(order and spacing of levels schematic)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
