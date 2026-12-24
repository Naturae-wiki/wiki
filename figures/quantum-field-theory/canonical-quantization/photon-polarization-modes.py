"""The four modes of the photon field in a covariant gauge.

Left: wave vector k and the two transverse polarization vectors, computed for k = (3, 0, 4) eV and
drawn in oblique projection. Right: norm of the one-quantum state of each of the four modes,
-g^(lambda lambda), and what becomes of it when the Gupta-Bleuler condition is imposed.
Used by content/quantum-field-theory/canonical-quantization/electromagnetic-field-quantization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/canonical-quantization/photon-polarization-modes.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def txt(x, y, s, anchor="middle", size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def svg(w, h, lines, text):
    return "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
                      f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">',
                      '<g fill="none" stroke-width="2" stroke-linejoin="round">', *lines, "</g>",
                      *text, "</svg>"]) + "\n"


W, H = 680, 290
L, T = [], []
OX, OY = 140, 180          # origin of the drawing on the left
K = (3.0, 0.0, 4.0)        # wave vector in eV
SIZE = hypot(K[0], K[2])
KHAT = tuple(c / SIZE for c in K)
E1 = (KHAT[2], 0.0, -KHAT[0])
E2 = (0.0, 1.0, 0.0)


def proj(v, r):
    """Oblique projection: x to the right, z up, y towards the back right."""
    return OX + r * (v[0] + 0.55 * v[1]), OY - r * (v[2] + 0.4 * v[1])


def arrow(v, r, color, dash=""):
    x, y = proj(v, r)
    n = hypot(x - OX, y - OY)
    ux, uy = (x - OX) / n, (y - OY) / n
    d = f' stroke-dasharray="{dash}"' if dash else ""
    L.append(f'<path d="M{OX} {OY}L{x - 8 * ux:.1f} {y - 8 * uy:.1f}" stroke="{color}"{d}/>')
    L.append(f'<path d="M{x:.1f} {y:.1f}L{x - 11 * ux - 5 * uy:.1f} {y - 11 * uy + 5 * ux:.1f}'
             f'L{x - 11 * ux + 5 * uy:.1f} {y - 11 * uy - 5 * ux:.1f}z" fill="{color}" stroke="none"/>')
    return x, y


# --- Left: the plane of the two transverse vectors, and k ---
corners = [proj(tuple(a * p + b * q for p, q in zip(E1, E2)), 85)
           for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
L.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in corners)
         + f'z" fill="#eef1f3" stroke="{INK}" stroke-width="0.7"/>')
x, y = arrow(KHAT, 165, INK)
T.append(txt(x + 8, y + 4, "k = (3, 0, 4) eV", "start"))
x, y = arrow(E1, 80, BLUE)
T.append(txt(x + 6, y + 16, "ε(1) = (0.8, 0, -0.6)", "start"))
x, y = arrow(E2, 92, RED, "7 4")
T.append(txt(x + 6, y - 3, "ε(2) = (0, 1, 0)", "start"))
T.append(txt(20, 24, "Transverse plane of a photon", "start", 13))

# --- Right: norms of the four modes ---
X0, Y0, DX, U = 375, 150, 76, 62
T.append(txt(X0 - 20, 24, "Norm of one quantum, by mode λ", "start", 13))
L.append(f'<path d="M{X0 - 14} {Y0}H{X0 + 4 * DX - 14}" stroke="{INK}" stroke-width="1"/>')
G = (1, -1, -1, -1)        # metric
NAMES = ("scalar", "transverse", "transverse", "longitudinal")
FILLS = (GREEN, BLUE, RED, GREEN)
for lam in range(4):
    norm = -G[lam]
    x = X0 + lam * DX
    top = Y0 - U if norm > 0 else Y0
    if lam in (1, 2):
        style = f'fill="{FILLS[lam]}" stroke="{FILLS[lam]}"'
    else:
        style = f'fill="#fff" stroke="{GREEN}" stroke-dasharray="5 3"'
    L.append(f'<rect x="{x}" y="{top}" width="44" height="{U}" {style}/>')
    T.append(txt(x + 22, Y0 - U - 8 if norm > 0 else Y0 + U - 8, f"{norm:+d}".replace("-", "−")))
    T.append(txt(x + 22, 238, f"λ = {lam}"))
    T.append(txt(x + 22, 253, NAMES[lam], size=11))
T.append(txt(X0 - 20, 277, "filled: physical;  dashed: cancel in the energy", "start", 11))
Path(__file__).with_suffix(".svg").write_text(svg(W, H, L, T), encoding="utf-8")
