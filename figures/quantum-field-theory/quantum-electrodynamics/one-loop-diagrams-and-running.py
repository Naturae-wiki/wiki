"""The three one-loop corrections of QED and the effective coupling they lead to.

Left: vacuum polarization, electron self-energy and vertex correction. Right: inverse effective
coupling 1/alpha(Q) for a spacelike photon, q^2 = -Q^2, from the exact one-loop integral, with the
electron alone and with all three charged leptons.
Used by content/quantum-field-theory/quantum-electrodynamics/one-loop-qed-corrections.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/quantum-electrodynamics/one-loop-diagrams-and-running.py
"""
from math import cos, hypot, log, log1p, pi, sin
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


W, H = 690, 330
L, T = [], []
ALPHA = 1 / 137.035999
MASSES = (0.51099895, 105.6583755, 1776.93)   # e, mu, tau in MeV


def pi_hat(q, m, n=400):
    """(2 alpha/pi) int_0^1 x(1-x) ln(1 + x(1-x) Q^2/m^2) dx, midpoint rule."""
    s = 0.0
    for i in range(n):
        x = (i + 0.5) / n
        s += x * (1 - x) * log1p(x * (1 - x) * (q / m) ** 2)
    return 2 * ALPHA / pi * s / n


def inverse_alpha(q, masses):
    return (1 - sum(pi_hat(q, m) for m in masses)) / ALPHA


def arc_photon(x, y, r, n):
    """Photon line along the upper half circle of radius r and centre (x, y)."""
    d = f"M{x - r} {y}"
    for i in range(n):
        a, b = pi - pi * (i + 0.5) / n, pi - pi * (i + 1) / n
        rr = r + (8 if i % 2 else -8)
        d += f"Q{x + rr * cos(a):.1f} {y - rr * sin(a):.1f} {x + r * cos(b):.1f} {y - r * sin(b):.1f}"
    return f'<path d="{d}" stroke="{RED}"/>'


# --- Left: diagrams ---
x = 130
y = 58
L += [wavy(x - 100, y, x - 28, y, 7), wavy(x + 28, y, x + 100, y, 7), dot(x - 28, y), dot(x + 28, y),
      f'<circle cx="{x}" cy="{y}" r="28" stroke="{BLUE}"/>',
      f'<path d="M{x - 5} {y - 33}l10 5l-10 5zM{x + 5} {y + 23}l-10 5l10 5z" fill="{BLUE}" stroke="none"/>']
T += [txt(x, y + 50, "(a) vacuum polarization"), txt(x - 88, y - 14, "q")]
y = 175
L += [fermion(x - 100, y, x - 38, y), fermion(x - 38, y, x + 38, y), fermion(x + 38, y, x + 100, y),
      arc_photon(x, y, 38, 11), dot(x - 38, y), dot(x + 38, y)]
T += [txt(x, y + 24, "(b) electron self-energy"), txt(x - 88, y - 10, "p")]
y = 250
L += [wavy(x, y - 26, x, y + 2, 3), fermion(x - 78, y + 48, x - 40, y + 26),
      fermion(x - 40, y + 26, x, y + 2), fermion(x, y + 2, x + 40, y + 26),
      fermion(x + 40, y + 26, x + 78, y + 48), wavy(x - 40, y + 26, x + 40, y + 26, 9),
      dot(x, y + 2), dot(x - 40, y + 26), dot(x + 40, y + 26)]
T += [txt(x, y + 66, "(c) vertex correction"), txt(x + 14, y - 14, "q")]

# --- Right: running coupling ---
XL, XR, YB, YT = 320, 670, 280, 40
LO, HI, AMIN, AMAX = -1, 5, 132.0, 137.5       # log10(Q/MeV) and 1/alpha


def px(lg):
    return XL + (lg - LO) / (HI - LO) * (XR - XL)


def py(a):
    return YB - (a - AMIN) / (AMAX - AMIN) * (YB - YT)


L.append(f'<path d="M{XL} {YT}V{YB}H{XR}" stroke="{INK}" stroke-width="1"/>')
for i, name in enumerate(("0.1 MeV", "", "10 MeV", "", "1 GeV", "", "100 GeV")):
    L.append(f'<path d="M{px(LO + i):.1f} {YB}v5" stroke="{INK}" stroke-width="1"/>')
    if name:
        T.append(txt(px(LO + i) - (10 if i == 6 else 0), YB + 19, name))
for a in range(132, 138):
    L.append(f'<path d="M{XL} {py(a):.1f}h-5" stroke="{INK}" stroke-width="1"/>')
    T.append(txt(XL - 8, py(a) + 4, a, "end"))
for masses, color, dash in ((MASSES[:1], BLUE, ""), (MASSES, RED, ' stroke-dasharray="7 4"')):
    pts = []
    for i in range(61):
        lg = LO + (HI - LO) * i / 60
        pts.append(f"{px(lg):.1f} {py(inverse_alpha(10 ** lg, masses)):.1f}")
    L.append(f'<path d="M{"L".join(pts)}" stroke="{color}"{dash}/>')
MZ = log(91188) / log(10)
for masses, color, dy in ((MASSES[:1], BLUE, -10), (MASSES, RED, 16)):
    a = inverse_alpha(91188, masses)
    L.append(f'<circle cx="{px(MZ):.1f}" cy="{py(a):.1f}" r="4" fill="{color}" stroke="none"/>')
    T.append(txt(px(MZ) + (0 if dy < 0 else -10), py(a) + dy, f"{a:.1f}", "middle" if dy < 0 else "end"))
T += [txt(XL, 24, "1/α(Q), one loop", "start"), txt((XL + XR) / 2, YB + 40, "momentum transfer Q"),
      txt(572, 110, "electron only", "start"), txt(574, 190, "e, μ and τ", "end")]
Path(__file__).with_suffix(".svg").write_text(svg(W, H, L, T), encoding="utf-8")
