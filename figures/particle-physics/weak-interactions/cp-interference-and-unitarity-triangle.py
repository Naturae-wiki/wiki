"""How a rate difference arises from two amplitudes, and the unitarity triangle.

Left: two amplitudes, 1 and r = 0.6, with strong phase 40 degrees and weak phase 50 degrees, added
in the complex plane for a decay (phase 40 + 50) and for its CP image (phase 40 - 50).
Right: the triangle V_ud V_ub* + V_cd V_cb* + V_td V_tb* = 0 divided by its second term, computed
from |V_us|, |V_cb|, |V_ub| and |V_td| (PDG 2024 fit, quoted in arXiv:2408.00394).
Used by content/particle-physics/weak-interactions/cp-violation.md.
Run: python figures/particle-physics/weak-interactions/cp-interference-and-unitarity-triangle.py
"""

from cmath import exp as cexp
from cmath import phase
from math import cos, degrees, radians, sin, sqrt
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
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 45 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


R, STRONG, WEAK = 0.6, 40, 50


def arc(c, r, a, b, color=INK):
    """Circular arc about pixel c from angle a to b (degrees, counterclockwise)."""
    return line([(c[0] + r * cos(radians(a + (b - a) * i / 12)),
                  c[1] - r * sin(radians(a + (b - a) * i / 12))) for i in range(13)], color, width=1)


out = []
# --- Left ---
SC, O = 150, (30, 210)
to = lambda z: (O[0] + SC * z.real, O[1] - SC * z.imag)
tip = to(1 + 0j)
full = [1 + R * cexp(1j * radians(STRONG + s * WEAK)) for s in (1, -1)]
out += [line([tip, (tip[0] + 105, tip[1])], INK, "1 3", 1),
        line([tip, to(1 + 1.0 * cexp(1j * radians(STRONG)))], INK, "1 3", 1)]
out.append(arrow(O, tip))
for z, color, dash in ((full[0], BLUE, ""), (full[1], RED, "7 4")):
    out += [arrow(tip, to(z), color, dash), arrow(O, to(z), color, dash, 3)]
out += [arc(tip, 40, 0, STRONG), arc(tip, 58, STRONG, STRONG + WEAK, BLUE), arc(tip, 58, STRONG - WEAK, STRONG, RED)]
out += [text(100, 228, "1"), text(tip[0] + 47, tip[1] - 14, "δ", "start", box=8),
        text(tip[0] + 31, tip[1] - 64, "φ", color=BLUE), text(tip[0] + 68, tip[1] - 16, "φ", color=RED),
        text(tip[0] - 8, tip[1] - 55, "r", "end", BLUE), text(tip[0] + 62, tip[1] + 28, "r", color=RED),
        text(88, 145, "A", color=BLUE, size=14), text(150, 250, "Ā", color=RED, size=14)]
out += [text(30, 66, "|A|² = 1.36", "start", BLUE), text(30, 86, "|Ā|² = 2.54", "start", RED)]
print([round(abs(z) ** 2, 3) for z in full])
# --- Right ---
VUS, VCB, VUB, VTD = 0.22501, 0.04183, 0.003732, 0.00858
c13 = sqrt(1 - VUB**2)
s12, s23, s13 = VUS / c13, VCB / c13, VUB
c12, c23 = sqrt(1 - s12**2), sqrt(1 - s23**2)
delta = 0.0
while abs(s12 * s23 - c12 * c23 * s13 * cexp(1j * delta)) < VTD:   # delta from |V_td|
    delta += 1e-5
vcd = -s12 * c23 - c12 * s23 * s13 * cexp(1j * delta)
apex = -(c12 * c13) * s13 * cexp(1j * delta) / (vcd * s23 * c13)
alpha, beta, gamma = phase((1 - apex) / -apex), -phase(1 - apex), phase(apex)
print(apex, [round(degrees(t), 1) for t in (alpha, beta, gamma)])
SC2, P = 235, (400, 210)
A, B = (P[0] + SC2 * apex.real, P[1] - SC2 * apex.imag), (P[0] + SC2, P[1])
out += [line([(P[0] - 15, P[1]), (P[0] + SC2 + 20, P[1])], width=1),
        line([(P[0], P[1] + 5), (P[0], 85)], width=1), line([P, A], BLUE, width=3),
        line([A, B], RED, "9 4", 3), line([P, B], width=3),
        line([A, (A[0], P[1])], INK, "1 3", 1), line([A, (P[0], A[1])], INK, "1 3", 1)]
out += [text(P[0], 228, "0"), text(B[0], 228, "1"), text(A[0], 228, f"{apex.real:.2f}", size=11),
        text(P[0] - 5, A[1] + 4, f"{apex.imag:.2f}", "end", size=11),
        text(P[0] + SC2 / 2 + 60, 252, "real part"), text(P[0] - 2, 76, "imaginary part")]
out += [arc(P, 24, 0, degrees(gamma)), arc(B, 48, 180 - degrees(beta), 180),
        arc(A, 18, degrees(gamma) - 180, -degrees(beta))]
out += [text(P[0] + 9, 204, "γ", "start"), text(B[0] - 64, 203, "β"), text(A[0] + 9, A[1] + 34, "α")]
out += [text(A[0] + 88, A[1] + 18, "R<tspan font-size='9' dy='3'>t</tspan><tspan dy='-3'> = " + f"{abs(1 - apex):.2f}</tspan>", "start", RED),
        text(A[0] + 6, A[1] - 14, "R<tspan font-size='9' dy='3'>u</tspan><tspan dy='-3'> = " + f"{abs(apex):.2f}</tspan>", "start", BLUE)]
save(out, 660, 215)
