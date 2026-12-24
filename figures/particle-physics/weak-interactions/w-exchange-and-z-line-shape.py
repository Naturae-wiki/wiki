"""Muon decay by W exchange, and the Z resonance for two, three and four light neutrinos.

Left: the contact interaction of Fermi theory opened up into the exchange of a W boson.
Right: lowest-order cross section e+ e- -> hadrons near the Z,
12 pi / M^2 * s G_ee G_had / ((s - M^2)^2 + s^2 G^2 / M^2), with the widths computed from G_F, M_Z
and sin^2(theta_W) and a total width G that grows with the number N of light neutrinos.
Radiation of photons by the beams, which lowers and skews the real curve, is left out.
Used by content/particle-physics/weak-interactions/w-and-z-bosons.md.
Run: python figures/particle-physics/weak-interactions/w-exchange-and-z-line-shape.py
"""

from math import pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="middle", color=INK, size=12, box=0):
    """Text at (x, y); box > 0 puts a white rectangle of that width behind it."""
    left = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
    rect = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>'
    return (rect if box else "") + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                                    f'fill="{color}" font-size="{size}">{s}</text>')


def line(pts, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def arrow(a, b, color=INK, dash="", width=2, at=1.0):
    """Line from a to b with an arrowhead at the fraction `at` of its length."""
    n = sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)
    ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    x, y = a[0] + at * n * ux, a[1] + at * n * uy
    p = " ".join(f"{x - 9 * ux + s * uy:.1f},{y - 9 * uy - s * ux:.1f}" for s in (4, -4))
    return line([a, b], color, dash, width) + f'<polygon points="{x:.1f},{y:.1f} {p}" fill="{color}"/>'


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


GF, MZ, S2, HC2 = 1.16638e-5, 91.1879, 0.23155, 0.389379e6  # GeV^-2, GeV, sin^2, GeV^2 nb
QCD = 1 + 0.118 / pi                                       # gluon correction for quark pairs


def width(t3, q, colors=1):
    """Partial width of Z -> f fbar in GeV."""
    left, right = t3 - q * S2, -q * S2
    rate = GF * MZ**3 / (3 * sqrt(2) * pi) * (left**2 + right**2) * colors
    return rate * (QCD if colors == 3 else 1)


NU, LEP = width(0.5, 0), width(-0.5, -1)
HAD = 2 * width(0.5, 2 / 3, 3) + 3 * width(-0.5, -1 / 3, 3)


def sigma(w, n):
    """Hadronic cross section (nb) at centre-of-mass energy w for n light neutrinos."""
    total, s, m2 = HAD + 3 * LEP + n * NU, w * w, MZ * MZ
    return 12 * pi / m2 * s * LEP * HAD / ((s - m2) ** 2 + s * s * total**2 / m2) * HC2


out = []
# --- Left: contact (top) and W exchange (bottom) ---
for y, title in ((62, "contact interaction"), (205, "W exchange")):
    out.append(text(150, y - 45, title))
v = (150, 72)
out += [arrow((45, 72), v, at=0.55), arrow(v, (255, 40), at=0.6), arrow(v, (255, 72), at=0.6),
        arrow((255, 104), v, at=0.5), f'<circle cx="150" cy="72" r="5" fill="{RED}"/>']
out += [text(36, 76, "μ⁻", "end"), text(262, 44, "ν<tspan font-size='9' dy='3'>μ</tspan>", "start"),
        text(262, 76, "e⁻", "start"), text(262, 108, "ν̄<tspan font-size='9' dy='3'>e</tspan>", "start"),
        text(142, 100, "G", "end", RED), text(142, 103, "F", "start", RED, 9),
        text(152, 100, "/ √2", "start", RED)]
a, b = (115, 205), (175, 250)
wave = [(a[0] + (b[0] - a[0]) * i / 60 + 4 * sin(i * pi / 5) * 0.6,
         a[1] + (b[1] - a[1]) * i / 60 - 4 * sin(i * pi / 5) * 0.8) for i in range(61)]
out += [arrow((45, 205), a, at=0.6), arrow(a, (255, 183), at=0.6), line(wave, BLUE),
        arrow(b, (255, 235), at=0.65), arrow((255, 275), b, at=0.45)]
out += [f'<circle cx="{p[0]}" cy="{p[1]}" r="4" fill="{RED}"/>' for p in (a, b)]
out += [text(36, 209, "μ⁻", "end"), text(262, 187, "ν<tspan font-size='9' dy='3'>μ</tspan>", "start"),
        text(262, 239, "e⁻", "start"), text(262, 279, "ν̄<tspan font-size='9' dy='3'>e</tspan>", "start"),
        text(132, 242, "W⁻", "end", BLUE), text(108, 224, "g", "end", RED), text(172, 268, "g", color=RED)]
# --- Right: line shape ---
X0, X1, Y0, Y1, W0, W1, SM = 372, 645, 25, 262, 88.0, 94.5, 50
px = lambda w: X0 + (w - W0) / (W1 - W0) * (X1 - X0)
py = lambda s: Y1 - s / SM * (Y1 - Y0)
out.append(line([(X0, Y0), (X0, Y1), (X1, Y1)], width=1))
for w in range(88, 95):
    out += [line([(px(w), Y1), (px(w), Y1 + 4)], width=1), text(px(w), Y1 + 17, w)]
for s in range(0, 51, 10):
    out += [line([(X0 - 4, py(s)), (X0, py(s))], width=1), text(X0 - 7, py(s) + 4, s, "end")]
out.append(text((X0 + X1) / 2, Y1 + 36, "centre-of-mass energy (GeV)"))
out.append(f'<text transform="translate({X0 - 36} {(Y0 + Y1) / 2:.0f}) rotate(-90)" '
           f'text-anchor="middle">cross section to hadrons (nb)</text>')
for i, (n, color, dash) in enumerate(((2, GREEN, "2 3"), (3, INK, ""), (4, RED, "8 4"))):
    pts = [(px(W0 + j * (W1 - W0) / 100), py(sigma(W0 + j * (W1 - W0) / 100, n))) for j in range(101)]
    out += [line(pts, color, dash), line([(568, 40 + 18 * i), (596, 40 + 18 * i)], color, dash),
            text(602, 44 + 18 * i, f"N = {n}", "start", color)]
    print(n, round(sigma(MZ, n), 2))
save(out, 660, 305)
