"""One-loop running of the three inverse gauge couplings, without and with superpartners.

Inverse couplings at M_Z from alpha^-1 = 127.9, sin^2(theta_W) = 0.2312, alpha_s = 0.118, with the
SU(5) normalization of hypercharge. Left: Standard Model coefficients (41/10, -19/6, -7).
Right: the same up to 1 TeV, then the minimal supersymmetric ones (33/5, 1, -3).
Used by content/particle-physics/beyond-the-standard-model/grand-unification.md.
Run: python figures/particle-physics/beyond-the-standard-model/running-gauge-couplings.py
"""

from math import log, log10, pi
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


def vtext(x, y, s):
    """Vertical axis title."""
    return f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>'


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


MZ, AINV, S2, AS = 91.19, 127.9, 0.2312, 0.118
START = (0.6 * (1 - S2) * AINV, S2 * AINV, 1 / AS)
SM, SUSY = (41 / 10, -19 / 6, -7), (33 / 5, 1, -3)
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
MS = 1000.0      # assumed common mass of the superpartners, GeV


def inverse(i, lg, susy):
    """1/alpha_i at mu = 10^lg GeV."""
    t = lg * log(10) - log(MZ)
    t1 = min(t, log(MS / MZ)) if susy else t
    return START[i] - (SM[i] * t1 + SUSY[i] * (t - t1)) / (2 * pi)


Y0, Y1 = 250, 34
STYLE = [(RED, ""), (BLUE, "8 4"), (GREEN, "2 3")]
out = []
for x0, susy, title in ((52, False, "Standard Model"), (372, True, "with superpartners at 1 TeV")):
    def px(lg):
        return x0 + (lg - 2) / 16 * 262

    def py(v):
        return Y0 - v / 65 * (Y0 - Y1)

    out += [line([(x0, Y1), (x0, Y0), (px(18), Y0)], INK, "", 1), text(px(10), 18, title)]
    for lg in (2, 6, 10, 14, 18):
        out += [line([(px(lg), Y0), (px(lg), Y0 + 4)], INK, "", 1),
                text(px(lg), Y0 + 18, "10" + str(lg).translate(SUP))]
    for v in range(0, 61, 20):
        out += [line([(x0 - 4, py(v)), (x0, py(v))], INK, "", 1), text(x0 - 7, py(v) + 4, v, "end")]
    out.append(text(px(10), Y0 + 38, "energy scale μ (GeV)"))
    for i, (color, dash) in enumerate(STYLE):
        pts = [log10(MZ), 3, 17.8] if susy else [log10(MZ), 17.8]
        out.append(line([(px(p), py(inverse(i, p, susy))) for p in pts], color, dash))
        lab = {0: (4.6, -9), 1: (4.6, -12), 2: (4.6, 18)}[i]
        out.append(text(px(lab[0]), py(inverse(i, lab[0], susy)) + lab[1],
                        f'1/α<tspan font-size="9" dy="3">{i + 1}</tspan>', "start", color))
out.append(vtext(14, 142, "inverse coupling"))
save(out, 660, 300)
