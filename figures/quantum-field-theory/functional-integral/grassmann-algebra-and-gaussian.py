"""The Grassmann algebra with two generators, and the Gaussian integral for one pair of variables.

Left: multiplication table, computed from the anticommutation rule. Right: the Gaussian integral
with coefficient a: a for a Grassmann pair, 1/a for one complex ordinary variable.
Used by content/quantum-field-theory/functional-integral/grassmann-variables.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/functional-integral/grassmann-algebra-and-gaussian.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 300
BASIS = [(), (1,), (2,), (1, 2)]
SUB = {1: "₁", 2: "₂"}


def product(p, q):
    """Sign and sorted generators of the product; sign 0 if a generator is repeated."""
    seq, sign = list(p + q), 1
    if len(set(seq)) < len(seq):
        return 0, ()
    for i in range(len(seq)):
        for j in range(len(seq) - 1 - i):
            if seq[j] > seq[j + 1]:
                seq[j], seq[j + 1], sign = seq[j + 1], seq[j], -sign
    return sign, tuple(seq)


def name(p):
    return "".join("θ" + SUB[k] for k in p) or "1"


def x(a):
    return 410 + a / 4 * 240


def y(v):
    return 250 - v / 4 * 215


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']

# --- Left: multiplication table ---
X0, Y0, CW, CH = 92, 66, 56, 46
out.append(f'<text x="{X0 + 2 * CW}" y="24">second factor</text>')
out.append(f'<text transform="translate(20 {Y0 + 2 * CH}) rotate(-90)">first factor</text>')
for i, p in enumerate(BASIS):
    out.append(f'<text x="{X0 + (i + .5) * CW:.0f}" y="54" font-size="15">{name(p)}</text>')
    out.append(f'<text x="58" y="{Y0 + (i + .5) * CH + 5:.0f}" font-size="15">{name(p)}</text>')
    for j, q in enumerate(BASIS):
        s, r = product(p, q)
        fill = {0: "#eeeae4", 1: "#ffffff", -1: "#f0d9d3"}[s]
        out.append(f'<rect x="{X0 + j * CW}" y="{Y0 + i * CH}" width="{CW}" height="{CH}" fill="{fill}" stroke="{INK}"/>')
        label = "0" if s == 0 else ("−" if s < 0 else "") + name(r)
        color = RED if s < 0 else INK
        out.append(f'<text x="{X0 + (j + .5) * CW:.0f}" y="{Y0 + (i + .5) * CH + 5:.0f}" font-size="15" fill="{color}">{label}</text>')
out.append(f'<text x="{X0 + 2 * CW}" y="{Y0 + 4 * CH + 24}">the exchange changes the sign</text>')

# --- Right: Gaussian integrals ---
ticks = "".join(f"M{x(k):.1f} 250v4M410 {y(k):.1f}h-4" for k in range(5))
out.append(f'<path d="M410 30V250H655{ticks}" fill="none" stroke="{INK}"/>')
pts = " ".join(f"{x(a):.1f},{y(1 / a):.1f}" for a in (0.25 + k * 0.075 for k in range(51)))
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append(f'<path d="M{x(0):.1f} {y(0):.1f}L{x(4):.1f} {y(4):.1f}" stroke="{RED}" stroke-width="2.4"/>')
for k in range(5):
    out.append(f'<text x="{x(k):.1f}" y="267">{k}</text><text x="402" y="{y(k) + 4:.1f}" text-anchor="end">{k}</text>')
out.append('<text x="530" y="288">coefficient a</text>')
out.append('<text transform="translate(378 140) rotate(-90)">Gaussian integral</text>')
out.append(f'<text x="{x(2.35):.1f}" y="{y(3.35):.1f}" fill="{RED}" text-anchor="end">Grassmann pair: a</text>')
out.append(f'<text x="{x(3):.1f}" y="{y(0.8):.1f}" fill="{BLUE}">complex number: 1/a</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
