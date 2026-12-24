"""The two tree-level diagrams of Compton scattering, Moller scattering and pair annihilation.

Time runs from left to right. Electron lines carry an arrow along the flow of charge number, so
the incoming positron has its arrow pointing backwards.
Used by content/quantum-field-theory/quantum-electrodynamics/tree-level-qed-processes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/quantum-electrodynamics/tree-level-diagrams.py
"""
from math import hypot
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


W, H = 690, 370
L, T = [], []


def compton(x, y):
    """Direct diagram: absorption first, then emission."""
    L.extend([fermion(x - 85, y + 35, x - 32, y), fermion(x - 32, y, x + 32, y),
              fermion(x + 32, y, x + 85, y + 35), wavy(x - 85, y - 40, x - 32, y, 6),
              wavy(x + 32, y, x + 85, y - 40, 6), dot(x - 32, y), dot(x + 32, y)])
    T.extend([txt(x - 92, y + 40, "p", "end"), txt(x + 92, y + 40, "p′", "start"),
              txt(x - 92, y - 38, "k", "end"), txt(x + 92, y - 38, "k′", "start"),
              txt(x, y + 20, "p + k")])


def compton_crossed(x, y):
    """Crossed diagram: emission first. The two photon lines cross without meeting."""
    L.extend([fermion(x - 85, y + 35, x - 32, y + 15), fermion(x - 32, y + 15, x + 32, y + 15),
              fermion(x + 32, y + 15, x + 85, y + 35), wavy(x - 85, y - 40, x + 32, y + 15, 11),
              wavy(x - 32, y + 15, x + 85, y - 40, 11), dot(x - 32, y + 15), dot(x + 32, y + 15)])
    T.extend([txt(x - 92, y + 40, "p", "end"), txt(x + 92, y + 40, "p′", "start"),
              txt(x - 92, y - 38, "k", "end"), txt(x + 92, y - 38, "k′", "start"),
              txt(x, y + 35, "p − k′")])


def moller(x, y, crossed):
    a, b = ((38, -38) if crossed else (-38, 38))
    L.extend([fermion(x - 80, y - 42, x, y - 28), fermion(x - 80, y + 42, x, y + 28),
              wavy(x, y - 28, x, y + 28, 6), dot(x, y - 28), dot(x, y + 28),
              fermion(x, y - 28, x + 84, y + a - (0 if crossed else 4)),
              fermion(x, y + 28, x + 84, y + b + (0 if crossed else 4))])
    T.extend([txt(x - 87, y - 38, "p₁", "end"), txt(x - 87, y + 46, "p₂", "end"),
              txt(x + 91, y - 38, "p₃", "start"), txt(x + 91, y + 46, "p₄", "start"),
              txt(x - 12, y + 4, "q² = u" if crossed else "q² = t", "end")])


def annihilation(x, y, crossed):
    ya, yb = ((38, -38) if crossed else (-38, 38))
    L.extend([fermion(x - 80, y - 42, x, y - 28), fermion(x, y - 28, x, y + 28),
              fermion(x, y + 28, x - 80, y + 42), wavy(x, y - 28, x + 84, y + ya, 11 if crossed else 8),
              wavy(x, y + 28, x + 84, y + yb, 11 if crossed else 8), dot(x, y - 28), dot(x, y + 28)])
    T.extend([txt(x - 87, y - 38, "p", "end"), txt(x - 87, y + 46, "p₊", "end"),
              txt(x + 91, y - 38, "k₁", "start"), txt(x + 91, y + 46, "k₂", "start"),
              txt(x - 12, y + 4, "p − k₂" if crossed else "p − k₁", "end")])


XA, XB = 300, 560
for y, name, how in ((65, "Compton", "add"), (185, "Møller", "subtract"), (305, "Annihilation", "add")):
    T.append(txt(14, y - 2, name, "start", 14))
    T.append(txt(14, y + 16, f"amplitudes {how}", "start", 11))
    T.append(txt((XA + XB) / 2, y + 7, "−" if how == "subtract" else "+", size=20))
for y in (125, 245):
    L.append(f'<path d="M14 {y}H{W - 14}" stroke="{INK}" stroke-width="0.5"/>')
compton(XA, 65)
compton_crossed(XB, 65)
moller(XA, 185, False)
moller(XB, 185, True)
annihilation(XA, 305, False)
annihilation(XB, 305, True)
Path(__file__).with_suffix(".svg").write_text(svg(W, H, L, T), encoding="utf-8")
