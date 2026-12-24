"""Von Neumann entropy of one qubit and of three pairs of qubits.

Left: entropy in bits against the length r of the Bloch vector, S = h((1 + r)/2), with the mixture
of the worked example and an electron spin in a field of 1 T at 1 K. Right: entropies of the parts
and of the whole for three pairs whose parts are all maximally mixed.
Used by content/quantum-mechanics/quantum-information-and-computation/von-neumann-entropy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/entropy-qubit-and-pairs.py
"""
from math import hypot, log2, tanh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color, dash="", width=2):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')


def rect(x, y, w, h, color=INK, fill="white", dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'stroke="{color}"{style}/>')


def axes(x0, x1, y0, y1, xticks, yticks, fx, fy):
    """Frame of a plot: x0..x1 and y0 (bottom)..y1 (top) in pixels, with labelled ticks."""
    path(f"M{x0} {y1}V{y0}H{x1}")
    for v in xticks:
        path(f"M{fx(v):.1f} {y0}v4")
        text(fx(v), y0 + 17, f"{v:g}")
    for v in yticks:
        path(f"M{x0} {fy(v):.1f}h-4")
        text(x0 - 7, fy(v) + 4, f"{v:g}", "end")


def save():
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


def entropy(probs):
    """Entropy in bits of a list of eigenvalues."""
    return sum(-p * log2(p) for p in probs if p > 0)


def qubit(r):
    return entropy(((1 + r) / 2, (1 - r) / 2))


def fx(r):
    return 52 + r * 260


def fy(v):
    return 262 - v / 1.12 * 226


axes(52, 312, 262, 36, (0, 0.25, 0.5, 0.75, 1), (0, 0.5, 1), fx, fy)
rs = [i / 40 for i in range(37)] + [0.92, 0.94, 0.96, 0.975, 0.985, 0.993, 0.998, 1]
curve([(fx(r), fy(qubit(r))) for r in rs], INK)
r_mix = hypot(0.25, 0.75)
r_spin = tanh(1.34499 / 2)  # splitting / k_B = 1.34499 K for g mu_B * 1 T, CODATA 2022
dot(fx(r_mix), fy(qubit(r_mix)), RED)
text(fx(r_mix) - 10, fy(qubit(r_mix)) + 6, f"mixture ρ, {qubit(r_mix):.3f}", "end", RED)
rect(fx(r_spin) - 4.5, fy(qubit(r_spin)) - 4.5, 9, 9, BLUE, BLUE)
text(fx(r_spin) - 10, fy(qubit(r_spin)) + 10, f"spin, 1 T, 1 K: {qubit(r_spin):.3f}", "end", BLUE)
text(fx(0) + 8, fy(1) - 9, "maximally mixed", "start")
text(fx(1) - 8, fy(0) - 8, "pure", "end")
text(fx(0.5), 300, "length of the Bloch vector")
vtext(16, 149, "entropy S (bits)")


def gy(v):
    return 262 - v / 2.24 * 226


axes(400, 664, 262, 36, (), (0, 1, 2), fx, gy)
vtext(370, 149, "entropy (bits)")
PAIRS = (("two random", "qubits", [0.25] * 4), ("mixture of", "00 and 11", [0.5, 0.5]),
         ("entangled", "pair", [1]))
for n, (line1, line2, eigenvalues) in enumerate(PAIRS):
    x = 412 + 86 * n
    values = (("A", 1, BLUE, ""), ("B", 1, GREEN, "5 3"), ("AB", entropy(eigenvalues), RED, "2 2"))
    for k, (name, v, color, dash) in enumerate(values):
        if v:
            rect(x + 24 * k, gy(v), 20, 262 - gy(v), color, "#ece6dc", dash)
        else:
            path(f"M{x + 24 * k} 262h20", color, 3)
        text(x + 24 * k + 10, gy(v) - 6, name, color=color)
    text(x + 34, 279, line1)
    text(x + 34, 294, line2)
save()
