"""Schwinger's diagram and the electron anomaly order by order.

Left: the one-loop vertex diagram with the Feynman parameters of its three internal lines. Right:
distance between the measured anomaly a_e and the QED series cut off after n loops, on a
logarithmic scale, with the coefficients of (alpha/pi)^n for identical leptons.
Used by content/quantum-field-theory/quantum-electrodynamics/anomalous-magnetic-moment.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/quantum-electrodynamics/electron-anomaly-by-order.py
"""
from math import hypot, log10, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py


def wavy(x1, y1, x2, y2, n):
    """Photon line: n half-waves of quadratic curves from (x1, y1) to (x2, y2)."""
    length = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    d, side = f"M{x1:.1f} {y1:.1f}", 1
    for i in range(n):
        s = length * (i + 0.5) / n
        e = length * (i + 1) / n
        d += (f"Q{x1 + ux * s - uy * 9 * side:.1f} {y1 + uy * s + ux * 9 * side:.1f} "
              f"{x1 + ux * e:.1f} {y1 + uy * e:.1f}")
        side = -side
    return f'<path d="{d}" stroke="{RED}"/>'


def fermion(x1, y1, x2, y2, color=BLUE):
    """Electron line with an arrow in the middle, pointing along the flow of charge number."""
    length = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    mx, my = (x1 + x2) / 2 + 4 * ux, (y1 + y2) / 2 + 4 * uy
    a = f"{mx - 9 * ux - 4.5 * uy:.1f} {my - 9 * uy + 4.5 * ux:.1f}"
    b = f"{mx - 9 * ux + 4.5 * uy:.1f} {my - 9 * uy - 4.5 * ux:.1f}"
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}"/>'
            f'<path d="M{a}L{mx:.1f} {my:.1f}L{b}z" fill="{color}" stroke="none"/>')


def dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}" stroke="none"/>'


def txt(x, y, s, anchor="middle", size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def svg(w, h, lines, text):
    return "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
                      f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">',
                      '<g fill="none" stroke-width="2" stroke-linejoin="round">', *lines, "</g>",
                      *text, "</svg>"]) + "\n"


W, H = 680, 300
L, T = [], []
ALPHA = 1 / 137.035999177                         # CODATA 2022
A_EXP = 0.00115965218059                          # Fan et al. 2023
COEFF = (0.5, -0.328478965579, 1.181241456587)    # mass-independent, one to three loops

# --- Left: vertex diagram ---
x, y = 140, 96
L += [wavy(x, y - 54, x, y, 5), fermion(x - 112, y + 118, x - 68, y + 72), fermion(x - 68, y + 72, x, y),
      fermion(x, y, x + 68, y + 72), fermion(x + 68, y + 72, x + 112, y + 118),
      wavy(x - 68, y + 72, x + 68, y + 72, 13), dot(x, y), dot(x - 68, y + 72), dot(x + 68, y + 72)]
T += [txt(x + 14, y - 28, "q = p′ − p", "start"), txt(x - 104, y + 88, "p", "end"),
      txt(x + 104, y + 88, "p′", "start"), txt(x - 44, y + 26, "k (x)", "end"),
      txt(x + 44, y + 26, "k′ = k + q (y)", "start"), txt(x, y + 98, "p − k (z)"),
      txt(x, 24, "One-loop vertex")]

# --- Right: residuals ---
XL, XR, YB, YT = 390, 660, 235, 45
LO, HI = -11, -2                                  # log10 of the residual


def py(v):
    return YB - (log10(v) - LO) / (HI - LO) * (YB - YT)


L.append(f'<path d="M{XL} {YT}V{YB}H{XR}" stroke="{INK}" stroke-width="1"/>')
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
for e in range(-10, -1, 2):
    y = py(10.0 ** e)
    L.append(f'<path d="M{XL} {y:.1f}h-5" stroke="{INK}" stroke-width="1"/>')
    T.append(txt(XL - 8, y + 4, "10" + str(e).translate(SUP), "end"))
total = 0.0
for n in range(4):
    if n:
        total += COEFF[n - 1] * (ALPHA / pi) ** n
    r = abs(A_EXP - total)
    x = XL + 16 + n * 64
    L.append(f'<rect x="{x}" y="{py(r):.1f}" width="40" height="{YB - py(r):.1f}" '
             f'fill="{BLUE if n % 2 else "#fff"}" stroke="{BLUE}"/>')
    mant, ex = f"{r:.1e}".split("e")
    T.append(txt(x + 20, py(r) - 7, f"{mant}·10" + str(int(ex)).translate(SUP), size=11))
    T.append(txt(x + 20, YB + 18, n))
T += [txt(XL - 40, 24, "|measured a − series up to n loops|", "start"),
      txt((XL + XR) / 2, YB + 40, "n (n = 0: Dirac, a = 0)")]
Path(__file__).with_suffix(".svg").write_text(svg(W, H, L, T), encoding="utf-8")
