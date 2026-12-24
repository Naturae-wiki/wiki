"""Kets, bras and their products, for a two-dimensional state space.

Left: a ket |psi> = 0.6|0> + 0.8|1> drawn against two orthonormal bases, {|0>, |1>} and
{|+>, |->} with |+-> = (|0> +- |1>)/sqrt(2). Each component <n|psi> is the length of the
projection |n><n|psi> of the ket onto a basis direction (real amplitudes, so the picture is a plane).
Right: in a basis a ket is a column and a bra a row, so <phi|psi> (row times column) is a number
and |psi><phi| (column times row) is a matrix, an operator.
Used by content/quantum-mechanics/postulates-and-formalism/dirac-notation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/postulates-and-formalism/bra-ket-components.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 320
OX, OY, S = 100, 270, 210       # left panel: origin in pixels and pixels per unit length
A0, A1 = 0.6, 0.8               # components of |psi> in the basis {|0>, |1>}
R = 1 / sqrt(2)


def pt(x, y):
    """Pixel coordinates of the point (x, y) of the left panel."""
    return OX + S * x, OY - S * y


def line(x0, y0, x1, y1, colour, width=1.6, dash="", head=False):
    a, b = pt(x0, y0)
    c, d = pt(x1, y1)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    marker = ' marker-end="url(#h)"' if head else ""
    return (f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{extra}{marker}/>')


def text(x, y, s, colour=INK, size=14, anchor="middle", style=""):
    st = ' font-style="italic"' if style == "i" else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{st}>{s}</text>')


def box(x, y, w, h, colour):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{colour}" '
            f'stroke-width="1.6" rx="3"/>')


parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    'font-family="sans-serif">',
    f'<defs><marker id="h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
    f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>',
]
# Basis {|0>, |1>}: solid axes.  Basis {|+>, |->}: dashed axes.
parts += [line(0, 0, 1.12, 0, INK, head=True), line(0, 0, 0, 1.0, INK, head=True),
          text(*pt(1.12, -0.09), "|0&gt;"), text(*pt(-0.1, 0.97), "|1&gt;")]
parts += [line(0, 0, 0.88, 0.88, GREEN, dash="6 4"), line(0, 0, -0.25, 0.25, GREEN, dash="6 4"),
          text(*pt(0.93, 0.9), "|+&gt;", GREEN), text(*pt(-0.25, 0.31), "|−&gt;", GREEN)]
# The ket itself.
parts += [line(0, 0, A0, A1, RED, width=2.6, head=True), text(*pt(A0 - 0.08, A1 + 0.05), "|ψ&gt;", RED, 16)]
# Projections onto |0> and |1>: dotted drop lines and the components on the axes.
parts += [line(A0, A1, A0, 0, BLUE, width=1.2, dash="2 3"), line(A0, A1, 0, A1, BLUE, width=1.2, dash="2 3"),
          text(*pt(A0, -0.09), "&lt;0|ψ&gt; = 0.6", BLUE, 13),
          text(*pt(-0.05, A1 - 0.02), "&lt;1|ψ&gt;", BLUE, 13, "end"),
          text(*pt(-0.05, A1 - 0.1), "= 0.8", BLUE, 13, "end")]
# Projection onto |+>: <+|psi> = (A0 + A1)/sqrt(2), foot of the perpendicular on the |+> axis.
c = (A0 + A1) * R
fx, fy = c * R, c * R
parts += [line(A0, A1, fx, fy, GREEN, width=1.2, dash="2 3")]
a, b = pt(fx, fy)
parts.append(f'<rect x="{a - 4:.1f}" y="{b - 4:.1f}" width="8" height="8" fill="{GREEN}"/>')
parts.append(text(a + 10, b + 18, f"&lt;+|ψ&gt; = {c:.2f}", GREEN, 13, "start"))

# Right panel: shapes of the products in a basis.
X = 420
parts.append(text(X + 130, 34, "In a basis", INK, 15))
# <phi|psi>: row times column gives a number.
parts += [box(X, 62, 70, 24, BLUE), text(X + 35, 79, "&lt;φ|", BLUE, 14),
          box(X + 82, 52, 24, 44, RED), text(X + 94, 79, "|ψ&gt;", RED, 12),
          text(X + 124, 79, "=", INK, 16), box(X + 140, 62, 24, 24, OCHRE),
          text(X + 152, 79, "c", OCHRE, 14, style="i"),
          text(X + 176, 70, "a number:", INK, 13, "start"),
          text(X + 176, 87, "the inner product", INK, 13, "start")]
# |psi><phi|: column times row gives a matrix.
y = 150
parts += [box(X, y, 24, 70, RED), text(X + 12, y + 40, "|ψ&gt;", RED, 12),
          box(X + 36, y + 23, 70, 24, BLUE), text(X + 71, y + 40, "&lt;φ|", BLUE, 14),
          text(X + 124, y + 40, "=", INK, 16), box(X + 140, y, 70, 70, OCHRE)]
for i in range(3):
    for j in range(3):
        parts.append(f'<circle cx="{X + 152 + 23 * j}" cy="{y + 12 + 23 * i}" r="3" fill="{OCHRE}"/>')
parts += [text(X + 222, y + 30, "an operator", INK, 13, "start"),
          text(X + 222, y + 47, "(a matrix)", INK, 13, "start")]
parts.append(text(X + 130, 290, "row × column = number, column × row = matrix", INK, 12))
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
