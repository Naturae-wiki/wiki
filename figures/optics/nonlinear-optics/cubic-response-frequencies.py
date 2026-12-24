"""Frequencies produced by a cubic response.

Left: photon diagrams of three processes (levels to scale for equal photon energies; the dashed
levels are virtual). Right: amplitudes of the cubic polarization for two input waves of equal
amplitude with frequencies in the ratio 10 : 11, from a numerical Fourier analysis of E^3.
Used by content/optics/nonlinear-optics/third-order-susceptibility.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/nonlinear-optics/cubic-response-frequencies.py
"""
from cmath import exp
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, YB = 660, 320, 262
E1 = 62                          # pixels per photon energy of a wave at omega

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<g fill="none" stroke-width="2">']


def arrow(x, y0, y1, color, dash=""):
    """Vertical arrow between two energies, in units of the photon energy."""
    a, b = YB - E1 * y0, YB - E1 * y1
    s = 1 if b > a else -1
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x} {a:.1f}V{b - 2 * s:.1f}" stroke="{color}"{d}/>'
            f'<path d="M{x - 4} {b - 9 * s:.1f}L{x} {b - s:.1f}l4 {-8 * s}" stroke="{color}"/>')


D = 0.1                          # omega_2 - omega_1 in units of omega_1
# x of the left edge, width, dashed levels, solid levels, arrows (energy from, to, colour, dash)
GROUPS = [
    (22, 78, (1, 2, 3), (0,), [(0, 1, INK, ""), (1, 2, INK, ""), (2, 3, INK, ""), (3, 0, RED, "7 4")]),
    (128, 92, (1, 2, 1 + D), (0,),
     [(0, 1, INK, ""), (1, 2, INK, ""), (2, 1 - D, BLUE, "2 3"), (1 - D, 0, RED, "7 4")]),
    (246, 60, (1,), (0, 2), [(0, 1, INK, ""), (1, 2, INK, "")]),
]
GROUPS[1] = (128, 92, (1, 2, 1 - D), (0,), GROUPS[1][4])
for x0, w, virtual, real, arrows in GROUPS:
    out += [f'<path d="M{x0} {YB - E1 * y:.1f}h{w}" stroke="{INK}" stroke-width="2.5"/>' for y in real]
    out += [f'<path d="M{x0} {YB - E1 * y:.1f}h{w}" stroke="{INK}" stroke-width="1" '
            'stroke-dasharray="3 3"/>' for y in virtual]
    for i, (a, b, color, dash) in enumerate(arrows):
        pos = x0 + w * (i + 0.5) / len(arrows)
        out.append(arrow(round(pos), a, b, color, dash))

# --- Right: Fourier amplitudes of (cos 10 t + cos 11 t)^3 ---
M = 256
S = [(cos(10 * t) + cos(11 * t)) ** 3 for t in (2 * pi * k / M for k in range(M))]
AMP = {n: 2 / M * abs(sum(s * exp(-2j * pi * n * k / M) for k, s in enumerate(S)))
       for n in (9, 10, 11, 12, 30, 31, 32, 33)}


def px(n):
    return 390 + (n - 9) * 32 if n < 20 else 530 + (n - 30) * 32


def py(a):
    return YB - a * 82


out.append(f'<path d="M368 40V{YB}H506m6 0H646M506 {YB + 6}l6 -12m0 12l6 -12" stroke="{INK}" '
           'stroke-width="1"/>')
out.append('<path d="' + "".join(f"M368 {py(a):.1f}h-5" for a in (0, 1, 2)) + f'" stroke="{INK}" '
           'stroke-width="1"/>')
for n, a in AMP.items():
    color = INK if n in (10, 11) else BLUE if n < 20 else RED
    dash = "" if n in (10, 11) else ' stroke-dasharray="2 3"' if n < 20 else ' stroke-dasharray="7 4"'
    out.append(f'<path d="M{px(n)} {YB}V{py(a):.1f}" stroke="{color}" stroke-width="5"{dash}/>')
out.append('</g><g text-anchor="middle">')
out += [f'<text x="{x}" y="{y}">{t}</text>' for x, y, t in (
    (61, 56, "third harmonic"), (174, 100, "four-wave"), (174, 116, "mixing"),
    (276, 100, "two-photon"), (276, 116, "absorption"),
    (61, 290, "ω+ω+ω"), (61, 306, "= 3ω"), (174, 290, "ω₁+ω₁"), (174, 306, "= ω₂+ω₃"),
    (276, 290, "ω+ω"), (507, 24, "amplitude of the terms of E³"),
    (438, 310, "near ω₁, ω₂"), (578, 310, "near 3ω₁"))]
label = {9: "2ω₁−ω₂", 10: "ω₁", 11: "ω₂", 12: "2ω₂−ω₁", 30: "3ω₁", 33: "3ω₂"}
out += [f'<text x="{px(n) + (-2 if n == 9 else 8 if n == 12 else 0)}" y="{YB + (20 if n != 9 and n != 12 else 34)}">{t}</text>'
        for n, t in label.items()]
out.append('</g><g text-anchor="end">')
out += [f'<text x="359" y="{py(a) + 4:.1f}">{a}</text>' for a in (0, 1, 2)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
