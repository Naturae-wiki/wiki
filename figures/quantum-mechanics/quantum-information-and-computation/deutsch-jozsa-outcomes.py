"""Deutsch-Jozsa algorithm: circuit, and probabilities of the results for three functions.

The three functions of n = 3 bits are the constant f = 1, the balanced f = x1 x2 XOR x3 and
f = x1 x2 x3, which is neither. The probabilities are computed from the sum over all inputs.
Used by content/quantum-mechanics/quantum-information-and-computation/deutsch-jozsa-algorithm.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/deutsch-jozsa-outcomes.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 372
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


def probabilities(f, n=3):
    """P(z) = |sum over x of (-1)^(f(x) + x.z) / 2^n|^2 for every string z."""
    size = 2 ** n
    result = []
    for z in range(size):
        total = 0
        for x in range(size):
            bits = [(x >> (n - 1 - i)) & 1 for i in range(n)]
            total += (-1) ** (f(*bits) + bin(x & z).count("1"))
        result.append((total / size) ** 2)
    return result


# --- Circuit ---
A, B = 48, 108
path(f"M150 {A}H530M150 {B}H530")
text(142, A + 4, "n qubits, all |0&gt;", "end")
text(142, B + 4, "one qubit, |1&gt;", "end")
for x in (166, 488):                                # slash: a bundle of n wires
    path(f"M{x - 4} {A + 8}l8 -16")
text(166, A - 14, "n")
gate(215, A, "H on each", 72)
gate(215, B, "H")
rect(300, A - 20, 80, B - A + 40, BLUE)
text(340, 74, "oracle", color=BLUE)
text(340, 92, 'U<tspan dy="3" font-size="9">f</tspan>', color=BLUE)
gate(436, A, "H on each", 72)
meter(525, A)
text(552, A + 4, "n-bit string z", "start")
text(538, B + 4, "not measured", "start")
for x, k in ((272, 1), (390, 2), (481, 3)):
    path(f"M{x} 20V136", RED, 1, "3 3")
    text(x, 151, f'ψ<tspan dy="3" font-size="9">{k}</tspan>', color=RED)

# --- Probabilities of the results ---
Y0, Y1 = 326, 206
PANELS = [(50, "constant: f = 1", lambda a, b, c: 1, BLUE),
          (268, "balanced: f = x₁x₂ ⊕ x₃", lambda a, b, c: (a * b) ^ c, GREEN),
          (486, "neither: f = x₁x₂x₃", lambda a, b, c: a * b * c, RED)]
for x0, title, f, color in PANELS:
    path(f"M{x0} {Y1}V{Y0}H{x0 + 184}")
    text(x0 + 92, 188, title, color=color)
    for v in (0, 0.5, 1):
        y = Y0 - v * (Y0 - Y1)
        path(f"M{x0} {y:.1f}h-4")
        text(x0 - 7, y + 4, f"{v:g}", "end")
    for z, p in enumerate(probabilities(f)):
        x = x0 + 14 + 22 * z
        if p > 0:
            rect(x - 6, Y0 - p * (Y0 - Y1), 12, p * (Y0 - Y1), color, color)
        text(x, Y0 + 15, f"{z:03b}", extra=' font-size="9"')
text(360, 362, "result z")
out.append('<text transform="translate(14 266) rotate(-90)" text-anchor="middle">probability</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
