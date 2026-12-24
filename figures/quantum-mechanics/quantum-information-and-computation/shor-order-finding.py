"""Order finding in Shor's algorithm: circuit, and distribution of the result for N = 21, a = 2.

The first register has t = 9 qubits (Q = 512). The order of 2 modulo 21 is r = 6, so the
result y falls near the multiples of 512/6. The distribution is summed exactly.
Used by content/quantum-mechanics/quantum-information-and-computation/shor-algorithm.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/shor-order-finding.py
"""
from cmath import exp, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 392
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def rect(x, y, w, h, color=INK, fill="white"):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'stroke="{color}"/>')


def dot(x, y, color=INK, r=4.5, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


def gate(x, y, s, w=28):
    """Box with the name of a gate, centred on the wire."""
    rect(x - w / 2, y - 14, w, 28)
    text(x, y + 4, s)


def meter(x, y):
    """Measurement in the computational basis."""
    rect(x - 18, y - 14, 36, 28)
    path(f"M{x - 11} {y + 7}a11 11 0 0 1 22 0M{x} {y + 7}l7 -13")


N, BASE, Q = 21, 2, 512
R = next(r for r in range(1, N) if pow(BASE, r, N) == 1)


def probability(y):
    """Sum over the classes x = x0 + j R of the squared modulus of the amplitude of y."""
    return sum(abs(sum(exp(2j * pi * x * y / Q) for x in range(x0, Q, R)) / Q) ** 2
               for x0 in range(R))


# --- Circuit ---
A, B = 48, 108
path(f"M160 {A}H540M160 {B}H540")
text(152, A + 4, "t qubits, all |0&gt;", "end")
text(152, B + 4, "n qubits, number 1", "end")
for y, s in ((A, "t"), (B, "n")):                   # slash: a bundle of wires
    path(f"M174 {y + 8}l8 -16")
    text(178, y - 13, s)
gate(236, A, "H on each", 72)
path(f"M340 {A}V{B - 14}")
dot(340, A)
gate(340, B, "multiply by aˣ mod N", 142)
rect(420, A - 14, 72, 28, BLUE)
text(456, A + 4, 'QFT', color=BLUE)
meter(526, A)
text(552, A + 4, "integer y", "start")
text(548, B + 4, "not measured", "start")
text(348, A - 8, "x", "start")

# --- Distribution of y ---
X0, X1, Y0, Y1 = 62, 662, 336, 176


def fx(y):
    return X0 + 10 + y / Q * (X1 - X0 - 20)


def fy(p):
    return Y0 - p / 0.2 * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}")
for v in (0, 0.05, 0.1, 0.15, 0.2):
    path(f"M{X0} {fy(v):.1f}h-4")
    text(X0 - 7, fy(v) + 4, f"{v:g}", "end")
for y in range(0, Q + 1, 128):
    path(f"M{fx(y):.1f} {Y0}v4")
    text(fx(y), Y0 + 17, str(y))
stems = [(y, probability(y)) for y in range(Q)]
path("".join(f"M{fx(y):.1f} {Y0}V{fy(p):.1f}" for y, p in stems if p > 3e-4), BLUE, 1.6)
for k in range(R):
    y = round(k * Q / R)
    p = stems[y][1]
    good = k in (1, 5)
    dot(fx(y), fy(p), RED if good else BLUE, 4, None if good else "white")
    color = RED if good else INK
    x, anchor = (fx(y), "middle") if k else (fx(y) + 10, "start")
    text(x, fy(p) - 24 if k else fy(p) + 4, f"y = {y}", anchor, color)
    text(x, fy(p) - 10 if k else fy(p) + 18, f"k/r = {k}/6" if k else "k = 0", anchor, color)
text((X0 + X1) / 2, 380, "result y of the first register")
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'probability</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
